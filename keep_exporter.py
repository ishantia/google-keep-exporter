import json
import argparse
from pathlib import Path


def export_notes(input_dir, output_file):
    input_path = Path(input_dir)

    if not input_path.exists():
        print(f"Input directory not found: {input_dir}")
        return

    json_files = list(input_path.glob("*.json"))

    if not json_files:
        print("No JSON files found.")
        return

    output_path = Path(output_file)
    if output_path.exists():
        answer = input(f"'{output_file}' already exists. Overwrite? [y/N]: ")
        if answer.strip().lower() != "y":
            print("Aborted.")
            return

    # Sort by creation timestamp when available, fall back to filename
    def sort_key(file):
        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data.get("createdTimestampUsec", 0)
        except Exception:
            return 0

    json_files = sorted(json_files, key=sort_key)

    count = 0
    failed = 0

    with open(output_file, "w", encoding="utf-8") as out:

        for file in json_files:
            try:
                with open(file, "r", encoding="utf-8") as f:
                    data = json.load(f)

                title = data.get("title", "Untitled")
                text = data.get("textContent", "")
                labels = data.get("labels", [])
                attachments = data.get("attachments", [])
                is_pinned = data.get("isPinned", False)
                is_archived = data.get("isArchived", False)
                is_trashed = data.get("isTrashed", False)

                out.write("=" * 70 + "\n")
                out.write(f"Title: {title}\n")

                if labels:
                    label_names = ", ".join(
                        l.get("name", "") for l in labels if l.get("name")
                    )
                    if label_names:
                        out.write(f"Labels: {label_names}\n")

                status_flags = []
                if is_pinned:
                    status_flags.append("Pinned")
                if is_archived:
                    status_flags.append("Archived")
                if is_trashed:
                    status_flags.append("Trashed")
                if status_flags:
                    out.write(f"Status: {', '.join(status_flags)}\n")

                out.write("=" * 70 + "\n\n")

                if text.strip():
                    out.write(text)
                else:
                    out.write("[No text content]")

                if attachments:
                    out.write("\n\nAttachments:\n")
                    for att in attachments:
                        out.write(f"  - {att.get('filePath', 'unknown')}\n")

                out.write("\n\n")

                count += 1
                print(f"Exported: {file.name}")

            except json.JSONDecodeError as e:
                failed += 1
                print(f"Failed (invalid JSON): {file.name} -> {e}")
            except Exception as e:
                failed += 1
                print(f"Failed: {file.name} -> {e}")

    print()
    print(f"Done! Exported {count} notes.")
    if failed:
        print(f"Skipped {failed} file(s) due to errors.")
    print(f"Output: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Export Google Keep Takeout JSON files into a single TXT file."
    )

    parser.add_argument(
        "input",
        help="Google Keep export directory"
    )

    parser.add_argument(
        "-o",
        "--output",
        default="Google_Keep_Export.txt",
        help="Output file name"
    )

    args = parser.parse_args()

    export_notes(
        args.input,
        args.output
    )


if __name__ == "__main__":
    main()