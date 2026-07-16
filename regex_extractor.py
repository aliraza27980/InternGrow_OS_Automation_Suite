import re


def extract_contacts(file_path):

    with open(file_path, "r") as file:
        text = file.read()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    phones = re.findall(r"\+92-\d{3}-\d{7}", text)

    print("\n📧 Email Addresses Found:")
    for email in emails:
        print(email)

    print("\n📱 Phone Numbers Found:")
    for phone in phones:
        print(phone)