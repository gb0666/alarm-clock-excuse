import os

ENTRY = "I decided your boss doesn't deserve you at 6 AM. You're welcome. Also, you're late."
LIMIT = 200

def main():
    if not ENTRY.strip():
        raise ValueError("entry is empty")
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
