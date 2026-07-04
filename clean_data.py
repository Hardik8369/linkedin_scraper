import csv

# Read raw data
with open("linkedin_data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

# Clean and organize
posts = []
current_post = {}

for row in rows[1:]:  # Skip header
    text = row[1].strip()
    
    # Detect author names (short text, no special chars)
    if len(text) < 50 and not any(
        word in text.lower() 
        for word in ["hiring", "fresher", "apply", 
                     "•", "₹", "http", "notification"]
    ):
        # Save previous post
        if current_post.get("author"):
            posts.append(current_post)
        current_post = {"author": text, "content": ""}
    
    # Detect post content (longer text)
    elif len(text) > 50:
        current_post["content"] = text[:200]

# Save last post
if current_post.get("author"):
    posts.append(current_post)

# Save cleaned data
with open("cleaned_data.csv", "w", 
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
            post.get("author", ""),
            post.get("content", "")[:150],
            "Cybersecurity",
            "Yes"
        ])
        print(f"Post {i+1}: {post.get('author', '')}")

print(f"\nTotal posts saved: {len(posts)}")
print("Saved to cleaned_data.csv!")