import json
import os
import re

NOTES_DIR = "sample_notes"
INDEX_FILE = "index.json"


def ensure_sample_notes() -> None:
    """Create sample_notes/ with starter files if it doesn't exist yet."""
    if os.path.isdir(NOTES_DIR):
        return
    os.makedirs(NOTES_DIR, exist_ok=True)
    samples = {
        "oop_notes.txt": (
            "Encapsulation keeps class data private and allows changes only through public methods.\n"
            "Constructors initialize object state when an object is created.\n"
            "Destructors clean up resources when an object goes out of scope."
        ),
        "coal_notes.txt": (
            "In MIPS assembly, jal jumps to a subroutine and stores the return address in $ra.\n"
            "The stack pointer $sp is used to save registers before calling nested functions.\n"
            "Bitwise instructions like andi and ori are used to check or set status flags."
        ),
    }
    for name, content in samples.items():
        with open(os.path.join(NOTES_DIR, name), "w", encoding="utf-8") as f:
            f.write(content)


def split_into_chunks(text: str, chunk_size: int = 180) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    words = cleaned.split(" ")
    chunks, current, current_len = [], [], 0
    for word in words:
        add_len = len(word) + (1 if current else 0)
        if current_len + add_len > chunk_size and current:
            chunks.append(" ".join(current))
            current, current_len = [word], len(word)
        else:
            current.append(word)
            current_len += add_len
    if current:
        chunks.append(" ".join(current))
    return chunks


def build_index() -> list[dict]:
    records = []
    for filename in sorted(os.listdir(NOTES_DIR)):
        if not filename.endswith(".txt"):
            continue
        path = os.path.join(NOTES_DIR, filename)
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        for i, chunk in enumerate(split_into_chunks(content), start=1):
            records.append({"source": filename, "chunk_id": i, "text": chunk})

    with open(INDEX_FILE, "w", encoding="utf-8") as out:
        json.dump(records, out, indent=2, ensure_ascii=False)
    return records


def tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def search_notes(records: list[dict], question: str) -> None:
    q_tokens = tokenize(question)
    if not q_tokens:
        print("Koi valid keyword nahi mila.")
        return

    scored = []
    for rec in records:
        overlap = len(q_tokens & tokenize(rec["text"]))
        if overlap > 0:
            scored.append((overlap, rec))

    scored.sort(key=lambda item: item[0], reverse=True)
    if not scored:
        print("Notes mein koi matching hissa nahi mila.\n")
        return

    print("\nTop Matches:")
    for score, rec in scored[:3]:
        print(f"- Source: {rec['source']} (chunk {rec['chunk_id']}, score={score})")
        print(f"  Text: {rec['text']}\n")


def main() -> None:
    ensure_sample_notes()
    records = build_index()
    print(f"CourseLens ready! Indexed {len(records)} chunks from '{NOTES_DIR}/'.")
    print("Apna sawal likho (ya band karne ke liye 'exit' likho).\n")

    while True:
        question = input("Search> ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            print("Bye!")
            break
        search_notes(records, question)


if __name__ == "__main__":
    main()