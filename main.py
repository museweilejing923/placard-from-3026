"""Placard from 3026: an air fryer, explained deadpan."""
import os, sys
ENTRY = "Air fryer, c. 2026: a small countertop oven whose owners maintained, often unprompted, that it was not a small oven, while using it nightly for frozen potatoes."
MAX_LEN = 280
SUBJECT_WORDS = ("Air fryer", "2026", "frozen potatoes")
VOICE_MARK = "often unprompted"
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("placard is blank")
    if len(line) > MAX_LEN: reject(f"placard runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("placard carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("placard is not UTF-8 encodable")
def validate_subject(line):
    for word in SUBJECT_WORDS:
        if word not in line: reject(f"placard must keep the words {word}")
def validate_voice(line):
    if VOICE_MARK not in line: reject("placard must keep the deadpan denial")
    if not line.endswith("."): reject("placard must close with a period")
def check_entry(line):
    validate_shape(line); validate_subject(line); validate_voice(line)
def emit(path):
    open(path, "wb").write(EXPECTED)
def confirm(path):
    if open(path, "rb").read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path)
    confirm(path)
if __name__ == "__main__":
    main()
