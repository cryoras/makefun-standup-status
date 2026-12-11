import os

# Shipped notes, speaker-ID repair, and a blocker make the standup complete.
# The cough label turns a transcription error into an unreachable task owner.
# Six action items give the mistake a concrete cost without padding the line.
ENTRY = "I shipped meeting notes. Now fixing speaker IDs. Blocked: [cough] owns six action items and nobody will give me its email."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
