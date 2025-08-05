import requests
import re
import os
import json
import sqlite3

# =======================
# CONFIG
# =======================
GUTENBERG_URL = "https://www.gutenberg.org/files/11339/11339-0.txt"
OUTPUT_DIR = "aesop_fables"
DB_FILE = "aesop_fables.db"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# =======================
# DOWNLOAD FABLES
# =======================
print("Downloading Aesop's Fables...")
response = requests.get(GUTENBERG_URL)
text = response.text

# Remove Gutenberg header and footer
start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK"
end_marker = "*** END OF THE PROJECT GUTENBERG EBOOK"
start_idx = text.find(start_marker)
end_idx = text.find(end_marker)
text = text[start_idx:end_idx]

# Split text into fables based on all-caps titles
fable_pattern = r"\n([A-Z][A-Z\s,.'-]+)\n"
splits = re.split(fable_pattern, text)

fables = []
for i in range(1, len(splits) - 1, 2):
    title = splits[i].title().strip()
    body = splits[i+1].strip()

    # Skip very short or invalid segments
    if len(body) < 50:
        continue

    # Compute metadata
    word_count = len(body.split())
    char_count = len(body)
    sentence_count = len(re.split(r'[.!?]', body))
    reading_time = round(word_count / 200, 2)  # ~200 WPM

    metadata = {
        "title": title,
        "word_count": word_count,
        "char_count": char_count,
        "sentence_count": sentence_count,
        "reading_time_minutes": reading_time
    }

    # Save JSON file for each fable
    title_sanitized = title.replace(' ', '_').replace('/', '_')
    # Remove illegal characters from filename
    title_sanitized = re.sub(r'[\r\n\t]', '', title_sanitized)
    filename = f"{OUTPUT_DIR}/{title_sanitized}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump({"metadata": metadata, "text": body}, f, indent=2, ensure_ascii=False)

    # Collect for database
    fables.append((title, body, word_count, char_count, sentence_count, reading_time))

import requests
import re
import os
import json
import sqlite3
import csv  # Add this import

# ... existing code ...

print(f"Processed {len(fables)} fables. Saving to SQLite database and CSV...")

# =======================
# CREATE SQLITE DATABASE
# =======================

conn = sqlite3.connect(DB_FILE)
c = conn.cursor()

# Create table
c.execute("""CREATE TABLE IF NOT EXISTS fables (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    text TEXT,
    word_count INTEGER,
    char_count INTEGER,
    sentence_count INTEGER,
    reading_time_minutes REAL
)""")

# Clear any existing data
c.execute("DELETE FROM fables")

# Insert all fables
c.executemany("""
INSERT INTO fables (title, text, word_count, char_count, sentence_count, reading_time_minutes)
VALUES (?, ?, ?, ?, ?, ?)""", fables)

conn.commit()

# =======================
# CREATE CSV FILE FOR METADATA
# =======================

metadata_csv = "aesop_fables_metadata.csv"
with open(metadata_csv, 'w', newline='', encoding="utf-8") as csvfile:
    fieldnames = ['title', 'word_count', 'char_count', 'sentence_count', 'reading_time_minutes']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    for fable in fables:
        metadata_dict = {
            "title": fable[0],
            "word_count": fable[2],
            "char_count": fable[3],
            "sentence_count": fable[4],
            "reading_time_minutes": fable[5]
        }
        writer.writerow(metadata_dict)

print(f"✅ Saved {len(fables)} fables into '{DB_FILE}', individual JSON files in '{OUTPUT_DIR}' folder, and metadata CSV file.")

conn.close()

print(f"✅ Saved {len(fables)} fables into '{DB_FILE}' and individual JSON files in '{OUTPUT_DIR}' folder.")
