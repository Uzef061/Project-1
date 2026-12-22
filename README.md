# Automated File Organizer

A small Python desktop utility built with Tkinter. It sorts files in a selected folder into category folders based on file extension.

## Requirements

- Python 3.9 or later
- Tkinter (included with most standard Windows Python installations)

## Run

```bash
python Fileorganizer.py
```

## Safety and behavior

- Select a folder explicitly before organizing it.
- Existing files are not overwritten; duplicate names receive a numbered suffix.
- Directories and symbolic links are skipped.
- File move errors are reported while other files continue to be processed.
- The selected folder is opened automatically on Windows after processing.
- The application does not recursively organize nested folders.

## Supported categories

Documents, Images, Videos, Audio, Archives, Programs, and Others.
