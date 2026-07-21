import os


def create_sample_files():

    source_folder = "Source_Files"

    os.makedirs(source_folder, exist_ok=True)

    sample_files = {
        "cat.jpg": "Sample image file",
        "resume.pdf": "Sample PDF document",
        "notes.txt": "These are sample notes.",
        "song.mp3": "Sample music file",
        "movie.mp4": "Sample video file",
        "program.py": "print('Hello World')",
        "contacts.txt": """Ali Raza
Email: alirazadev.work@gmail.com
Phone: +92-300-1234567

Ahmed
Email: ahmed@gmail.com
Phone: +92-321-9876543
"""
    }

    for filename, content in sample_files.items():

        file_path = os.path.join(source_folder, filename)

        if not os.path.exists(file_path):

            with open(file_path, "w", encoding="utf-8") as file:

                file.write(content)