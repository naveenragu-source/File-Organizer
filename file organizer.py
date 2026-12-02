#File Organizer
import os
import shutil

folder_path =input("Enter the folder path :")

# 1. List files (skip subfolders)
def list_files(folder_path):
    """Return only files (not subfolders) in the folder."""
    return [f for f in os.listdir(folder_path)
            if os.path.isfile(os.path.join(folder_path, f))]

# 2. Get extensions correctly
def get_extensions(files):
    """Return set of lowercase extensions (e.g. {'.pdf', '.jpg'})."""
    return {os.path.splitext(f)[1].lower() for f in files if os.path.splitext(f)[1]}

# 3. Group files by extension
def group_by_extension(files):
    """Return dict: {'.pdf': ['a.pdf', 'b.pdf'], '.jpg': [...]}"""
    grouped = {}
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        if not ext:
            ext = "no_extension"
        grouped.setdefault(ext, []).append(f)
    return grouped

# 4. Safe folder creation
def create_directory(parent_path, new_dir):
    """Create a folder if it doesn't exist. Return its full path."""
    full_path = os.path.join(parent_path, new_dir)
    os.makedirs(full_path, exist_ok=True)
    return full_path

# 5. Main organizer
def organize(folder_path, ext_to_category):
    """Move files into category folders."""
    if not os.path.isdir(folder_path):
        print(f"❌ Folder not found: {folder_path}")
        return

    files = list_files(folder_path)
    grouped = group_by_extension(files)

    for ext, file_list in grouped.items():
        category = ext_to_category.get(ext, "Others")
        dest_folder = create_directory(folder_path, category)

        for filename in file_list:
            source = os.path.join(folder_path, filename)
            try:
                shutil.move(source, dest_folder)    
                print(f"✅ Moved: {filename} → {category}/")
            except Exception as e:
                print(f"⚠️ Failed: {filename} — {e}")

if __name__ == "__main__":
    ext_to_category = {
        ".pdf": "PDF_files",
        ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
        ".txt": "Text",
        ".mp3": "Audio",
        ".mp4": "Videos",
    }
    organize(folder_path, ext_to_category)
