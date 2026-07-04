import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import os

# ── Load Data ────────────────────────────────────────────────────────────────
df = pd.read_csv("cleaned_linkedin_data.csv")
print(f"Total posts loaded: {len(df)}")
print(f"Columns: {list(df.columns)}\n")

os.makedirs("charts", exist_ok=True)

# ── Helper: save chart ───────────────────────────────────────────────────────
def save_chart(filename, title):
    plt.title(title, fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig(f"charts/{filename}", dpi=150)
    plt.close()
    print(f"Saved: charts/{filename}")

# ════════════════════════════════════════════════════════════════════════════
# CHART 1 — Average Engagement by Topic (Niche)
# ════════════════════════════════════════════════════════════════════════════
topic_eng = df.groupby("topic")["total_engagement"].mean().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
bars = plt.bar(topic_eng.index, topic_eng.values, color=["#0077B5", "#00A0DC", "#005F8E"])
plt.xlabel("Niche")
plt.ylabel("Average Total Engagement")
for bar, val in zip(bars, topic_eng.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{val:.0f}", ha='center', fontsize=10)
save_chart("1_engagement_by_topic.png", "Average Engagement by Niche")

# ════════════════════════════════════════════════════════════════════════════
# CHART 2 — Average Engagement by Hook Style
# ════════════════════════════════════════════════════════════════════════════
hook_eng = df.groupby("hook_style")["total_engagement"].mean().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
colors = plt.cm.Blues([0.9, 0.75, 0.6, 0.45, 0.3])
bars = plt.bar(hook_eng.index, hook_eng.values, color=colors)
plt.xlabel("Hook Style")
plt.ylabel("Average Total Engagement")
for bar, val in zip(bars, hook_eng.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{val:.0f}", ha='center', fontsize=10)
save_chart("2_engagement_by_hook.png", "Average Engagement by Hook Style")

# ════════════════════════════════════════════════════════════════════════════
# CHART 3 — Average Engagement by Content Category
# ════════════════════════════════════════════════════════════════════════════
cat_eng = df.groupby("content_category")["total_engagement"].mean().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
bars = plt.bar(cat_eng.index, cat_eng.values, color="#0077B5")
plt.xlabel("Content Category")
plt.ylabel("Average Total Engagement")
for bar, val in zip(bars, cat_eng.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{val:.0f}", ha='center', fontsize=10)
save_chart("3_engagement_by_category.png", "Average Engagement by Content Category")

# ════════════════════════════════════════════════════════════════════════════
# CHART 4 — CTA vs No CTA Engagement
# ════════════════════════════════════════════════════════════════════════════
cta_eng = df.groupby("has_cta")["total_engagement"].mean()

plt.figure(figsize=(6, 5))
bars = plt.bar(["No CTA", "Has CTA"] if "no" in cta_eng.index else cta_eng.index,
               cta_eng.values, color=["#999999", "#0077B5"])
plt.ylabel("Average Total Engagement")
for bar, val in zip(bars, cta_eng.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{val:.0f}", ha='center', fontsize=11)
save_chart("4_cta_vs_no_cta.png", "Does a Call-To-Action Help Engagement?")

# ════════════════════════════════════════════════════════════════════════════
# CHART 5 — Post Count by Author Type
# ════════════════════════════════════════════════════════════════════════════
author_counts = df["author_type"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(author_counts.values, labels=author_counts.index,
        autopct='%1.0f%%', colors=["#0077B5","#00A0DC","#005F8E","#66B2D6","#CCE5F3"],
        startangle=140)
save_chart("5_author_type_distribution.png", "Post Distribution by Author Type")

# ════════════════════════════════════════════════════════════════════════════
# CHART 6 — Likes vs Comments scatter (engagement quality)
# ════════════════════════════════════════════════════════════════════════════
colors_map = {"Cybersecurity": "#0077B5", "Embedded Systems": "#00A0DC", "Computer Networking": "#005F8E"}
plt.figure(figsize=(8, 5))
for topic, group in df.groupby("topic"):
    plt.scatter(group["likes"], group["comments"],
                label=topic, color=colors_map.get(topic, "gray"), s=80, alpha=0.8)
plt.xlabel("Likes")
plt.ylabel("Comments")
plt.legend()
save_chart("6_likes_vs_comments.png", "Likes vs Comments by Niche")

# ════════════════════════════════════════════════════════════════════════════
# INSIGHTS SUMMARY
# ════════════════════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("INSIGHTS SUMMARY")
print("="*60)

print("\n1. ENGAGEMENT BY NICHE:")
for topic, val in topic_eng.items():
    print(f"   {topic}: {val:.1f} avg engagement")

print("\n2. BEST PERFORMING HOOK STYLE:")
print(f"   → {hook_eng.index[0]} ({hook_eng.values[0]:.1f} avg engagement)")

print("\n3. BEST PERFORMING CONTENT CATEGORY:")
print(f"   → {cat_eng.index[0]} ({cat_eng.values[0]:.1f} avg engagement)")

print("\n4. CTA IMPACT:")
for label, val in cta_eng.items():
    print(f"   {label}: {val:.1f} avg engagement")

print("\n5. TOP 5 POSTS BY TOTAL ENGAGEMENT:")
top5 = df.nlargest(5, 'total_engagement')[['topic','hook_style','content_category','total_engagement','content_preview']]
for _, row in top5.iterrows():
    print(f"   [{row['topic']}] {row['hook_style']} | {row['content_category']} | {row['total_engagement']} eng")
    print(f"   Preview: {str(row['content_preview'])[:80]}...")
    print()

print("="*60)
print("All charts saved in the 'charts/' folder.")
print("="*60)