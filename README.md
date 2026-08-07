# Google Keep Exporter

A simple Python script that converts a [Google Takeout](https://takeout.google.com/) export of Google Keep notes into a single, readable `.txt` file.

Google Takeout exports each Keep note as a separate `.json` (and `.html`) file, which is inconvenient to browse or search. This script reads all the `.json` files in a Keep export folder and merges them into one plain-text file, sorted by creation date.

## Features

- Merges all notes into a single `.txt` file
- Sorts notes by creation date (falls back to filename if the timestamp is missing)
- Includes note title, labels, and status (Pinned / Archived / Trashed)
- Lists attached file names (images, etc.) for each note
- Skips corrupted/invalid JSON files without stopping the whole export
- Asks for confirmation before overwriting an existing output file

## Requirements

- Python 3.7+
- No external dependencies (uses only the standard library)

## Usage

1. Request your data from [Google Takeout](https://takeout.google.com/) and select only **Keep**.
2. Extract the downloaded archive. Inside, you'll find a folder like `Takeout/Keep/` containing `.json` files for each note.
3. Run the script:

```bash
python keep_exporter.py "path/to/Takeout/Keep" -o notes.txt
```

### Arguments

| Argument         | Description                           | Default                  |
| ---------------- | ------------------------------------- | ------------------------ |
| `input`          | Path to the Google Keep export folder | _(required)_             |
| `-o`, `--output` | Name/path of the output `.txt` file   | `Google_Keep_Export.txt` |

### Example

```bash
python keep_exporter.py "C:\Users\me\Desktop\Takeout\Keep" -o my_notes.txt
```

## Output format

Each note is written like this:

```
======================================================================
Title: Example Note
Labels: Personal, Ideas
Status: Pinned
======================================================================

This is the note's text content.

Attachments:
  - 1756839840437.217490087.png
```

## Notes & limitations

- Checklist-type notes (`listContent`) are not specially formatted — only plain text notes are supported.
- Attachments are listed by filename only; the actual image/file content is not embedded in the output.
- `⚠️` The exported `.txt` file will contain whatever was in your original notes, including any passwords or sensitive info you may have stored in Keep. Handle the output file carefully and avoid committing it to version control.

## License

MIT
