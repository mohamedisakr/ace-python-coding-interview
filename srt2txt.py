from re import sub
from pathlib import Path

file_path = r"J:/Videos/Knowledge Management - Note Taking/LinkedIn How to Learn a New Topic Quickly/01 - Introduction/01 - Learn faster for personal and professional success.srt"
raw_data = Path(file_path).read_text(encoding="utf-8-sig")
dialogue = [
    row.strip()
    for row in raw_data.splitlines()
    if row.strip() and not row.strip().isdigit() and "-->" not in row
]
cleaned_text = sub(r"<[^>]+>", "", "\n".join(dialogue))
print(cleaned_text)


# from re import sub
# from pathlib import Path
# file_path = r"J:/Videos/Knowledge Management - Note Taking/LinkedIn How to Learn a New Topic Quickly/01 - Introduction/01 - Learn faster for personal and professional success.srt"
# raw_data = Path(file_path).read_text(encoding="utf-8-sig")
# dialogue = [row.strip() for row in raw_data.splitlines() if row.strip() and not row.strip().isdigit() and "-->" not in row]
# # Path("output.txt").write_text(sub(r"<[^>]+>", "", "\n".join(dialogue)), encoding="utf-8")
# text_content = sub(r"<[^>]+>", "", "\n".join(dialogue)), encoding="utf-8"
# print(text_content)