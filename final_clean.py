import csv

# These are junk words to skip
JUNK_WORDS = [
    "for business", "all filters", "notifications",
    "yes, i'd join", "i'd like to contribute",
    "can mentor others", "not interested now",
    "high-paying career", "passion for technology",
    "protecting businesses", "learning something new",
    "tutelr", "fastforward", "digital marketing",
    "sort by", "date posted", "content type",
    "from member", "top match", "reset"
]

def is_junk(text):
    text_lower = text.lower().strip()
    for junk in JUNK_WORDS:
        if junk in text_lower:
            return True
    return False

# Read raw data
with open("linkedin_data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

# Find real posts
posts = []
current_author = ""
current_content = ""

for row in rows[1:]:
    text = row[1].strip()
    
    # Skip junk
    if is_junk(text):
        continue
        
    # Skip empty
    if not text:
        continue

    # Short text = author name
    if len(text) < 60 and "•" not in text and "₹" not in text:
        # Save previous post first
        if current_author and current_content:
            posts.append({
                "author": current_author,
                "content": current_content
            })
        current_author = text
        current_content = ""

    # Long text = post content
    elif len(text) > 60:
        current_content = text[:200]

# Save last post
if current_author and current_content:
    posts.append({
        "author": current_author,
        "content": current_content
    })

# Save to final CSV
with open("final_data.csv", "w",
          newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "post_number",
        "author",
        "content_preview",
        "topic",
        "fresher_relevant"
    ])

    for i, post in enumerate(posts):
        writer.writerow([
            i+1,
            post["author"],
            post["content"],
            "Cybersecurity",
            "Yes"
        ])
        print(f"Post {i+1}: {post['author']}")

print(f"\nClean posts saved: {len(posts)}")
print("Saved to final_data.csv!")