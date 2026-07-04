import csv

# All 3 files
files = [
    "final_linkedin_data.csv",
    "embedded_data.csv",
    "networking_data.csv"
]

# Combine all into one
all_rows = []

for file in files:
    try:
        with open(file, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)
            # Skip header for all except first
            if all_rows:
                rows = rows[1:]
            all_rows.extend(rows)
        print(f"Read {file} successfully!")
    except Exception as e:
        print(f"Error reading {file}: {e}")

# Save combined file
with open("combined_linkedin_data.csv", "w",
          newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(all_rows)

print(f"\nTotal rows combined: {len(all_rows)}")
print("Saved to combined_linkedin_data.csv!")