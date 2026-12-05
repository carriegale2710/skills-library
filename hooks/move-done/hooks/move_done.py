"""Move ticked to-dos from TODO.md to CHANGELOG.md, word for word.

Ticked lines (`- [x]`) and any indented lines under them (blank lines between
paragraphs included) go under today's `## YYYY-MM-DD` heading at the top of CHANGELOG.md (newest first).
Runs in the project root (CLAUDE_PROJECT_DIR).
Does nothing if TODO.md is missing or no line is ticked, so it is safe to run on every save.
As a PostToolUse hook it only acts when the edited file (stdin JSON `tool_input.file_path`) is the root TODO.md.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys
import tempfile

try:
    import fcntl
except ImportError:  # no flock (Windows): run unlocked
    fcntl = None

ROOT = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
TODO = ROOT / "TODO.md"
CHANGELOG = ROOT / "CHANGELOG.md"
TITLE = "# Changelog"
TICKED = re.compile(r"^(\s*)[-*] \[[xX]\] ")
FENCE = re.compile(r"^\s*(```|~~~)")


def fenced(lines):
    """Flag per line: True for fence markers and lines inside a fenced code block."""
    flags, inside = [], False
    for l in lines:
        marker = bool(FENCE.match(l))
        flags.append(inside or marker)
        if marker:
            inside = not inside
    return flags


def write_atomic(path, text):
    """Write via temp file in the same dir, then replace, so a failed write leaves `path` intact."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        if path.exists():
            os.chmod(tmp, path.stat().st_mode & 0o7777)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def indent(line):
    """Leading whitespace in columns (tab stops of 4, as in Markdown)."""
    line = line.expandtabs(4)
    return len(line) - len(line.lstrip())


def split_todo(lines):
    keep, done = [], []
    skip = fenced(lines)
    i = 0
    while i < len(lines):
        m = None if skip[i] else TICKED.match(lines[i])
        if not m:
            keep.append(lines[i])
            i += 1
            continue
        level = indent(m.group(1) + "x")
        done.append(lines[i])
        i += 1
        while i < len(lines):
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j == len(lines) or indent(lines[j]) <= level:
                break
            done.extend(lines[i:j + 1])
            i = j + 1
    return keep, done


def add_to_changelog(done):
    heading = f"## {datetime.date.today().isoformat()}"
    text = CHANGELOG.read_text(encoding="utf-8") if CHANGELOG.exists() else ""
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        lines = [TITLE, ""] + lines
    heads = [i for i, f in enumerate(fenced(lines)) if not f and lines[i].startswith("## ")]
    first = heads[0] if heads else None
    if first is not None and lines[first].strip() == heading:
        end = heads[1] if len(heads) > 1 else len(lines)
        while end > first + 1 and not lines[end - 1].strip():
            end -= 1
        lines[end:end] = done
    else:
        at = first if first is not None else len(lines)
        block = [heading] + done + [""]
        if at > 0 and lines[at - 1].strip():
            block = [""] + block
        lines[at:at] = block
    write_atomic(CHANGELOG, "\n".join(lines).rstrip() + "\n")


def edited_todo():
    """Return the edited root todo file (basename matched case-insensitively), else None."""
    try:
        path = json.loads(sys.stdin.read())["tool_input"]["file_path"]
    except (ValueError, KeyError, TypeError):
        return None
    full = pathlib.Path(os.path.abspath(ROOT / str(path)))
    same = lambda p: os.path.normcase(os.path.abspath(p))
    if same(full.parent) == same(ROOT) and full.name.casefold() == TODO.name.casefold():
        return full
    return None


def main():
    todo = edited_todo()
    if not todo or not todo.exists():
        return
    # One lock across the TODO read -> CHANGELOG write, so parallel hook runs cannot drop a task.
    lock = None
    if fcntl:
        name = "move_done-" + hashlib.sha1(str(ROOT).encode()).hexdigest()[:16] + ".lock"
        lock = open(os.path.join(tempfile.gettempdir(), name), "w")
        fcntl.flock(lock, fcntl.LOCK_EX)
    try:
        text = todo.read_text(encoding="utf-8")
        keep, done = split_todo(text.splitlines())
        if not done:
            return
        # TODO first; any failure or interrupt from here on (even after the replace) puts TODO back.
        try:
            write_atomic(todo, "\n".join(keep) + "\n")
            add_to_changelog(done)
        except BaseException:
            write_atomic(todo, text)
            raise
    finally:
        if lock:
            lock.close()


if __name__ == "__main__":
    main()
