#!/usr/bin/env python3
import os
import re

def find_duplicate_trainings(train_dir="train"):
    course_data_map = {}
    pattern = re.compile(r"\[COURSE DATA\](.*?)\[END COURSE DATA\]", re.DOTALL)

    for root, dirs, files in os.walk(train_dir):
        for f in files:
            if f.endswith(".mrc"):
                path = os.path.join(root, f)
                try:
                    with open(path, "r", encoding="utf-8", errors="ignore") as file_obj:
                        content = file_obj.read()
                    match = pattern.search(content)
                    if match:
                        raw_data = match.group(1)
                        lines = [line.strip() for line in raw_data.splitlines() if line.strip()]
                        data_key = "\n".join(lines)
                        
                        base_name = re.sub(r"^W\d{2}D\d+[-_]", "", f)
                        course_data_map.setdefault(data_key, []).append((path, f, base_name))
                except Exception as e:
                    print(f"Error reading {path}: {e}")

    duplicates = {data: entries for data, entries in course_data_map.items() if len(entries) > 1}
    print(f"Found {len(duplicates)} groups of files with identical [COURSE DATA]:")
    for i, (data, entries) in enumerate(duplicates.items(), 1):
        print(f"\nGroup {i} ({len(entries)} files):")
        for path, f, base_name in entries:
            print(f"  - {path} (Base name: {base_name})")

if __name__ == "__main__":
    find_duplicate_trainings()
