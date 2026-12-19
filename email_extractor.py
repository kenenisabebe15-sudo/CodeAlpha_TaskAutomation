import os
import re
import shutil
import urllib.request

def organize_jpg_files():
    print("\n--- 📁 TASK A: ORGANIZE .JPG FILES ---")
    source_dir = input("Enter folder path to scan (press Enter for current folder '.'): ").strip() or "."
    if not os.path.isdir(source_dir):
        print("⚠️ Directory does not exist.")
        return

    dest_dir = os.path.join(source_dir, "Organized_JPGs")
    jpg_files = [f for f in os.listdir(source_dir) if f.lower().endswith(".jpg") and os.path.isfile(os.path.join(source_dir, f))]

    if not jpg_files:
        print(f"ℹ️ No .jpg files found in '{os.path.abspath(source_dir)}'.")
        return

    os.makedirs(dest_dir, exist_ok=True)
    for filename in jpg_files:
        shutil.move(os.path.join(source_dir, filename), os.path.join(dest_dir, filename))
        print(f"  Moved: {filename} -> Organized_JPGs/")

    print(f"✅ Successfully moved {len(jpg_files)} .jpg file(s)!")

def extract_emails_from_txt():
    print("\n--- 📧 TASK B: EXTRACT EMAILS FROM .TXT ---")
    input_file = input("Enter input .txt filename (press Enter for 'sample_contacts.txt'): ").strip() or "sample_contacts.txt"
    output_file = "extracted_emails.txt"

    if not os.path.exists(input_file):
        sample_data = (
            "Internship Contact List:\n"
            "Primary Support: support@codealpha.tech\n"
            "HR Lead: hr.team@codealpha.tech\n"
            "Developer: alex.dev99@example.org\n"
            "Ignore broken strings like user@.com or admin@localhost\n"
        )
        with open(input_file, "w", encoding="utf-8") as f:
            f.write(sample_data)
        print(f"ℹ️ Created sample file '{input_file}' automatically.")

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = list(dict.fromkeys(re.findall(pattern, text)))

    with open(output_file, "w", encoding="utf-8") as out:
        for email in emails:
            out.write(email + "\n")

    print(f"✅ Extracted {len(emails)} unique email(s) to '{output_file}':")
    for idx, email in enumerate(emails, 1):
        print(f"  {idx}. {email}")

def scrape_webpage_title():
    print("\n--- 🌐 TASK C: SCRAPE WEBPAGE TITLE ---")
    url = input("Enter webpage URL (press Enter for 'https://python.org'): ").strip() or "https://python.org"
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            html = response.read().decode("utf-8", errors="ignore")

        match = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
        title = match.group(1).strip() if match else "No <title> tag found"

        with open("scraped_title.txt", "w", encoding="utf-8") as out:
            out.write(f"URL: {url}\nTitle: {title}\n")

        print(f"✅ Webpage Title: {title}")
        print("📁 Saved result to 'scraped_title.txt'.")
    except Exception as e:
        print(f"⚠️ Could not fetch webpage: {e}")

def main():
    print("=" * 52)
    print("🤖 PYTHON TASK AUTOMATION SUITE 🤖")
    print("=" * 52)

    while True:
        print("\nSelect an Automation Tool:")
        print("  1. Move all .jpg files into a dedicated folder")
        print("  2. Extract email addresses from a .txt file")
        print("  3. Scrape and save a webpage title")
        print("  4. Exit")

        choice = input("\nEnter choice (1-4): ").strip()
        if choice == "1":
            organize_jpg_files()
        elif choice == "2":
            extract_emails_from_txt()
        elif choice == "3":
            scrape_webpage_title()
        elif choice == "4":
            print("Exiting Automation Suite. Goodbye!")
            break
        else:
            print("⚠️ Invalid selection. Choose 1-4.")

if __name__ == "__main__":
    main()


