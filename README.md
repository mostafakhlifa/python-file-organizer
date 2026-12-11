# File Organizer

A small Python script that cleans up a messy folder by sorting its files
into subfolders by type: **Images, Documents, Videos, Audio, Archives, Others**.

## What it does

- Moves every file directly inside a folder into a subfolder for its type
- `--dry-run` shows what would happen without moving anything
- Never overwrites: if a file with the same name already exists in the
  target folder, the moved file is renamed (e.g. `photo (1).jpg`)
- Leaves subfolders alone — only files in the folder itself are moved

## How to run it (Windows)

```bat
python organize.py "C:\Users\YourName\Downloads"
```

Preview first (nothing is moved):

```bat
python organize.py "C:\Users\YourName\Downloads" --dry-run
```

On Mac/Linux:

```bash
python3 organize.py ~/Downloads
python3 organize.py ~/Downloads --dry-run
```

## Example

Before:

```
Downloads/
  photo.jpg  report.pdf  song.mp3  movie.mp4  notes.txt  backup.zip
```

After:

```
Downloads/
  Images/photo.jpg
  Documents/report.pdf  Documents/notes.txt
  Audio/song.mp3
  Videos/movie.mp4
  Archives/backup.zip
```

## Requirements

- Python 3.6 or newer — no extra packages needed (standard library only)
