Python File Organizer Automation

Overview

The Python Automated File Organizer Tool is a command-line utility that automatically organizes files within a directory into categorized folders based on their file extensions. The script scans a target directory, identifies file types, creates appropriate folders if they do not exist, and moves the files accordingly.


---

 Features

* Automatically scans a directory for files
* Detects file types using extensions
* Creates folders for file categories if they do not exist
* Moves files into appropriate folders
* Handles unknown file types by placing them in an **Others** directory
* Cross-platform compatible using proper path handling

---

File Categories

The script organizes files into the following folders:

| Category  | Supported Extensions                              |
| --------- | ------------------------------------------------- |
| Images    | .jpg, .jpeg, .png, .gif, .bmp, .svg, .tiff        |
| Documents | .pdf, .doc, .docx, .txt, .xls, .xlsx, .ppt, .pptx |
| Videos    | .mp4, .mov, .avi, .mkv, .flv, .wmv                |
| Audio     | .mp3, .wav, .aac, .flac, .ogg, .wma               |
| Archives  | .zip, .rar, .tar, .gz, .7z                        |
| Others    | Any unsupported file type                         |

---

Technologies Used

* Python 3
* Standard Python libraries:

  * os (filesystem operations)
  * shutil (file movement operations)

---

How It Works

1. The script prompts the user to enter a directory path.
2. It scans all files in the directory.
3. Each file's extension is identified.
4. The script determines the appropriate category.
5. If the category folder does not exist, it is created automatically.
6. The file is moved into the correct folder.

---


Installation

Clone the repository:

```
git clone https://github.com/yourusername/file_organizer_Automation.git
```

Navigate into the project folder:

```
cd file_organizer_Automation
```

Run the script:

```
file_organizer.py
```

Enter the directory path you want to organize when prompted.

