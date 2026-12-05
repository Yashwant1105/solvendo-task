"""Turn Claude Code session logs (.jsonl) into readable Markdown.

    python export_transcript.py OUT.md SESSION1.jsonl [SESSION2.jsonl ...]
                                [--redact WORD ...]

Keeps every prompt and every reply in full. Tool calls are shown as one line
each, and tool output is shortened. Harness-only records (API bookkeeping,
system reminders, hidden reasoning, context summaries) are left out.

Redaction is generic: nothing about a particular person is written here.
- Email addresses are replaced, except a short allow-list.
- The folder name after any "Users" directory (C:\\Users\\<name>, /c/Users/<name>,
  /Users/<name>, /home/<name>) becomes <user>, as does the owner column of
  `ls -l` listings and the user segment of Claude Code's project folder name.
- The current account's home-folder name, and its dot-separated parts, are
  looked up at run time and replaced wherever they appear as whole words.
- Extra words can be passed with --redact.
- Lines naming files from outside the project that look personal (CVs,
  certificates, reports, mail exports) are replaced.
"""
import json
import os
import re
import sys

TOOL_INPUT_LIMIT = 400
TOOL_OUTPUT_LIMIT = 700

KEEP_EMAILS = {"hr@solvendo.io", "noreply@anthropic.com"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
USER_PATH = re.compile(r"(?i)((?:\b[a-z]:|/[a-z]|)[\\/]+(?:users|home)[\\/]+)(?!<user>)[^\\/\s\"'`<>|:]+")
PROJECT_SLUG = re.compile(r"(?i)(\b[a-z]--Users-)[^-\\/\s]+")
LS_OWNER = re.compile(r"(?m)^([dl-][rwxst-]{9}\S*\s+\d+\s+)\S+")
PERSONAL_FILE = re.compile(r"(?i)\b(internship|certificate|resume|curriculum vitae|cv\b|gmail - |"
                           r"report\.pdf|notes_?\w*\.docx|template\.doc)")
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)


def account_words():
    """Name of the current home folder and its parts, found at run time."""
    name = os.path.basename(os.path.expanduser("~").rstrip("\\/"))
    parts = {name, *name.split(".")}
    return {p for p in parts if len(p) >= 4}


def make_redactor(extra_words=()):
    words = sorted(account_words() | set(extra_words), key=len, reverse=True)
    word_pattern = (re.compile(r"(?i)(?<![\w])(" + "|".join(map(re.escape, words)) + r")(?![a-z])")
                    if words else None)

    def redact(text):
        text = EMAIL.sub(lambda m: m.group(0) if m.group(0) in KEEP_EMAILS
                         else "[email redacted]", text)
        text = USER_PATH.sub(r"\1<user>", text)
        text = PROJECT_SLUG.sub(r"\1<user>", text)
        text = LS_OWNER.sub(r"\1<user>", text)
        if word_pattern:
            text = word_pattern.sub("<user>", text)
        return "\n".join("[personal file name redacted]" if PERSONAL_FILE.search(line) else line
                         for line in text.split("\n"))
    return redact


def shorten(text, limit):
    text = text.strip()
    return text if len(text) <= limit else text[:limit] + f" … [{len(text) - limit} more characters]"


def result_text(content):
    if isinstance(content, str):
        return content
    parts = []
    for item in content or []:
        if isinstance(item, dict) and item.get("type") == "text":
            parts.append(item.get("text", ""))
        elif isinstance(item, dict):
            parts.append(f"[{item.get('type')}]")
    return "\n".join(parts)


def render_record(record):
    """Markdown for one log record, or None if it is harness-only."""
    kind = record.get("type")
    message = record.get("message") or {}
    if kind not in ("user", "assistant") or record.get("isMeta"):
        return None
    if record.get("isCompactSummary"):
        return ("> **[Claude Code inserted an automatic summary of the earlier conversation here "
                "(its context limit was reached). The summary is omitted; the messages it "
                "summarises appear earlier in this file.]**")
    content = message.get("content")
    if isinstance(content, str):
        content = [{"type": "text", "text": content}]
    out = []
    for item in content or []:
        if not isinstance(item, dict):
            continue
        t = item.get("type")
        if t == "text":
            text = REMINDER.sub("", item.get("text", "")).strip()
            if not text:
                continue
            if kind == "user":
                if text.startswith("<ide_opened_file>") or text.startswith("<local-command"):
                    continue
                out.append(f"### User\n\n{text}")
            else:
                out.append(f"**Claude:**\n\n{text}")
        elif t == "tool_use":
            args = json.dumps(item.get("input", {}), ensure_ascii=False)
            out.append(f"`tool: {item.get('name')}` {shorten(args, TOOL_INPUT_LIMIT)}")
        elif t == "tool_result":
            body = REMINDER.sub("", result_text(item.get("content"))).strip()
            if body:
                out.append(f"~~~text\n{shorten(body, TOOL_OUTPUT_LIMIT)}\n~~~")
    return "\n\n".join(out) if out else None


def export(paths, out_path, extra_words=()):
    redact = make_redactor(extra_words)
    sections = []
    for n, path in enumerate(paths, 1):
        with open(path, encoding="utf-8") as f:
            records = [json.loads(line) for line in f]
        stamps = sorted(r["timestamp"] for r in records if r.get("timestamp"))
        body = [render_record(r) for r in records]
        sections.append(f"## Session {n} ({stamps[0][:16].replace('T', ' ')} to "
                        f"{stamps[-1][:16].replace('T', ' ')} UTC)\n\n"
                        + "\n\n".join(b for b in body if b))
    text = "\n\n---\n\n".join(sections).replace("\r\n", "\n").replace("\r", "\n")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(redact(text) + "\n")


def main(argv):
    extra = []
    if "--redact" in argv:
        i = argv.index("--redact")
        argv, extra = argv[:i], argv[i + 1:]
    if len(argv) < 2:
        sys.exit(__doc__)
    export(argv[1:], argv[0], extra)


if __name__ == "__main__":
    main(sys.argv[1:])
