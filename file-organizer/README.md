# File Organizer

A Python script that automatically organizes files in a directory by date and file type.

## Features

- Detects file types: JPG, PDF, DOCX
- Creates folder structure: `/YYYY-MM-DD/FileType/`
- Runs automatically every minute
- Ignores hidden and temporary files

## Setup

1. Clone or download this project
2. Install required dependencies:
pip install -r requirements.txt
3. Place the `organizer.py` script in the directory you want to organize
4. Run the script:
python organizer.py


## Usage

The script will automatically:
- Create dated folders (e.g., `2025-09-17`)
- Create subfolders for each file type (e.g., `pdf`, `jpg`, `docx`)
- Move files to the appropriate folders
- Run continuously every minute

## Stopping the Script

Press `Ctrl+C` to stop the script.

## File Type Support

Currently supports:
- Images: .jpg, .jpeg, .png, .gif, .bmp
- Documents: .pdf, .docx, .doc

Other file types will be placed in an "other" folder.
