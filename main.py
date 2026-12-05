import os

SENTENCE = "Your calendar is full because saying no feels rude, and your future keeps paying for every yes you were too polite to refuse."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
