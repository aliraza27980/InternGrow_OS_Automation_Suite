from file_sorter import sort_files
from zip_manager import create_zip
from notification import show_notification
from regex_extractor import extract_contacts
from sample_files import create_sample_files


SOURCE_FOLDER = "Source_Files"
DESTINATION_FOLDER = "Sorted_Files"
create_sample_files()

try:
    extract_contacts("Source_Files/contacts.txt")

    sort_files(SOURCE_FOLDER, DESTINATION_FOLDER)

    create_zip("Sorted_Files", "Sorted_Files_Backup.zip")

    show_notification()

except FileNotFoundError:
    print("❌ Source_Files folder or contacts.txt not found.")

except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")