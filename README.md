# OS Automation Suite

## 📌 Project Overview

OS Automation Suite is a Python automation project that automatically organizes files into different folders based on their file type. It can also extract contact information from a text file, create a ZIP backup of the sorted files, display a desktop notification, and save logs of all operations.

---

## 🚀 Features

- Sorts files automatically into folders.
- Supports Images, Documents, Videos, Music, Programs, and Others.
- Extracts email addresses from a text file.
- Extracts phone numbers from a text file.
- Creates a ZIP backup of the sorted files.
- Displays a desktop notification after completion.
- Saves logs in a log file.

---

## 📂 Project Structure

```
InternGrow_OS_Automation_Suite/
│
├── Source_Files/
├── Sorted_Files/
│   ├── Documents/
│   ├── Images/
│   ├── Music/
│   ├── Videos/
│   ├── Programs/
│   └── Others/
│
├── Logs/
│   └── automation_log.txt
│
├── file_sorter.py
├── regex_extractor.py
├── zip_manager.py
├── notification.py
├── logger.py
├── main.py
├── requirements.txt
└── README.md
```

---

## 🛠 Technologies Used

- Python 3
- os
- shutil
- re
- zipfile
- plyer
- tqdm

---

## ▶️ How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python main.py
```

---

## 📋 Sample Output

```
Email Addresses Found:
ali123@gmail.com
ahmed@gmail.com

Phone Numbers Found:
+92-300-1234567

contacts.txt moved to Documents

ZIP file created successfully.

Automation Completed
```

---

## 📦 Output

The project will:

- Sort files into folders.
- Extract email addresses.
- Extract phone numbers.
- Create a ZIP backup.
- Save logs.
- Show a desktop notification.

---

## 👨‍💻 Author

**Ali Raza**

Python Developer | AI Automation Learner

Internship Project - InternGrow