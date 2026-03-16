import os
import shutil

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".tiff"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    
    "Others": []  # Default category for files with unknown extensions
}

def organize_files(directory):
    files = os.listdir(directory)
    
    for file in files:
        file_path = os.path.join(directory, file)
        if os.path.isfile(file_path):
            file_extension = os.path.splitext(file)[1].lower()
            moved = False

            for category, extensions in file_types.items():
                if file_extension in extensions:
                    category_dir = os.path.join(directory, category)
                    if not os.path.exists(category_dir):
                        os.makedirs(category_dir)
                    shutil.move(file_path, os.path.join(category_dir, file))
                    print(f"Moved: {file} -> {category}/")
                    moved = True
                    break

            if not moved:
                others_dir = os.path.join(directory, "Others")
                if not os.path.exists(others_dir):
                    os.makedirs(others_dir)
                shutil.move(file_path, os.path.join(others_dir, file))
                print(f"Moved: {file} -> Others/")

if __name__ == "__main__":
    directory = input("Enter the directory path to organize: ")
    organize_files(directory)
    print("File organization completed!")
