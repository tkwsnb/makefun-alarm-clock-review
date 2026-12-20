from pathlib import Path

ALARM_CLAUSE = "One star: screams at dawn like a tiny landlord collecting rent"
SNOOZE_CLAUSE = "and the snooze button is nine minutes of false hope."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return ", ".join((ALARM_CLAUSE, SNOOZE_CLAUSE))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
