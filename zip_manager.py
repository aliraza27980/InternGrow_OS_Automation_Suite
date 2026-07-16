import zipfile
import os
from logger import write_log


def create_zip(folder_to_zip, zip_name):

    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zip_file:

        for foldername, subfolders, filenames in os.walk(folder_to_zip):

            for filename in filenames:

                file_path = os.path.join(foldername, filename)

                zip_file.write(file_path)

    print(f"✅ ZIP file created successfully: {zip_name}")
    write_log(f"ZIP file created successfully: {zip_name}")