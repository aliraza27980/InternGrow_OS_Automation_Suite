import os
import shutil
from tqdm import tqdm
from logger import write_log

# Dictionary that stores file types and their extensions
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Programs": [".exe", ".msi", ".py"]
}


def sort_files(source_folder, destination_folder):

    # Get all files from Source_Files folder
    files = os.listdir(source_folder)
    print("\nSorting Files...\n")

    # Check each file one by one
    for file in tqdm(files, desc="Sorting Files", unit="file"):

        file_path = os.path.join(source_folder, file)

        # Ignore folders
        if os.path.isfile(file_path):

            moved = False

            # Check every category
            for folder_name, extensions in FILE_TYPES.items():

                # Match file extension
                if file.lower().endswith(tuple(extensions)):

                    destination = os.path.join(destination_folder, folder_name)

                    shutil.move(file_path, os.path.join(destination, file))

                    print(f"✅ {file} moved to {folder_name}")
                    write_log(f"{file} moved to {folder_name}")

                    moved = True

                    break

            # If extension not found
            if not moved:

                destination = os.path.join(destination_folder, "Others")

                shutil.move(file_path, os.path.join(destination, file))

                print(f"✅ {file} moved to Others")
                write_log(f"{file} moved to Others")