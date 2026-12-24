input_file = "backend/data/train/text"
output_file = "backend/data/train/text_cleaned"
seen = set()
with open(input_file, "r", encoding="utf-8") as f, open(output_file, "w", encoding="utf-8") as out:
    for line in f:
        if line.strip() not in seen:
            seen.add(line.strip())
            out.write(line)
print("Cleaned text file saved as backend/data/train/text_cleaned")