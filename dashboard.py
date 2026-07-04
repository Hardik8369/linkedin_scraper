import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LinkedIn Content Intelligence",
    page_icon="🔗",
    layout="wide"
)

# ── Load Data ────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_linkedin_data.csv")

df = load_data()

# ── Sidebar Filters ──────────────────────────────────────────────────────────
st.sidebar.title("🔍 Filters")
selected_topic = st.sidebar.multiselect(
    "Select Niche",
    options=df["topic"].unique().tolist(),
    default=df["topic"].unique().tolist()
)
selected_hook = st.sidebar.multiselect(
    "Hook Style",
    options=df["hook_style"].unique().tolist(),
    default=df["hook_style"].unique().tolist()
)
selected_category = st.sidebar.multiselect(
    "Content Category",
    options=df["content_category"].unique().tolist(),
    default=df["content_category"].unique().tolist()
)

filtered = df[
    df["topic"].isin(selected_topic) &
    df["hook_style"].isin(selected_hook) &
    df["content_category"].isin(selected_category)
]

# ── Header ───────────────────────────────────────────────────────────────────
st.title("🔗 LinkedIn Content Intelligence Dashboard")
st.markdown("**Niches:** Cybersecurity · Embedded Systems · Computer Networking | **Posts:** 29 real scraped posts")
st.markdown("---")

# ── KPI Cards ────────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Posts", len(filtered))
col2.metric("Avg Engagement", f"{filtered['total_engagement'].mean():.0f}")
col3.metric("Top Engagement", filtered['total_engagement'].max())
col4.metric("Niches Covered", filtered['topic'].nunique())

st.markdown("---")

# ── Row 1: Engagement by Niche + Hook Style ──────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("📊 Avg Engagement by Niche")
    topic_eng = filtered.groupby("topic")["total_engagement"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(topic_eng.index, topic_eng.values, color=["#0077B5", "#00A0DC", "#005F8E"])
    ax.set_ylabel("Avg Total Engagement")
    for bar, val in zip(bars, topic_eng.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{val:.0f}", ha='center', fontsize=10)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col_b:
    st.subheader("🎣 Avg Engagement by Hook Style")
    hook_eng = filtered.groupby("hook_style")["total_engagement"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(hook_eng.index, hook_eng.values, color="#0077B5")
    ax.set_ylabel("Avg Total Engagement")
    for bar, val in zip(bars, hook_eng.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{val:.0f}", ha='center', fontsize=10)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ── Row 2: Content Category + CTA Impact ────────────────────────────────────
col_c, col_d = st.columns(2)

with col_c:
    st.subheader("📁 Avg Engagement by Content Category")
    cat_eng = filtered.groupby("content_category")["total_engagement"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(cat_eng.index, cat_eng.values, color="#005F8E")
    ax.set_ylabel("Avg Total Engagement")
    for bar, val in zip(bars, cat_eng.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{val:.0f}", ha='center', fontsize=10)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col_d:
    st.subheader("📣 CTA vs No CTA")
    cta_eng = filtered.groupby("has_cta")["total_engagement"].mean()
    labels = ["No CTA" if x == "no" else "Has CTA" for x in cta_eng.index]
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(labels, cta_eng.values, color=["#999999", "#0077B5"])
    ax.set_ylabel("Avg Total Engagement")
    for bar, val in zip(bars, cta_eng.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{val:.0f}", ha='center', fontsize=11)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ── Row 3: Author Type Pie + Scatter ────────────────────────────────────────
col_e, col_f = st.columns(2)

with col_e:
    st.subheader("👤 Author Type Distribution")
    author_counts = filtered["author_type"].value_counts()
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.pie(author_counts.values, labels=author_counts.index,
           autopct='%1.0f%%',
           colors=["#0077B5","#00A0DC","#005F8E","#66B2D6","#CCE5F3"],
           startangle=140)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col_f:
    st.subheader("💬 Likes vs Comments by Niche")
    colors_map = {
        "Cybersecurity": "#0077B5",
        "Embedded Systems": "#00A0DC",
        "Computer Networking": "#005F8E"
    }
    fig, ax = plt.subplots(figsize=(6, 4))
    for topic, group in filtered.groupby("topic"):
        ax.scatter(group["likes"], group["comments"],
                   label=topic, color=colors_map.get(topic, "gray"), s=80, alpha=0.8)
    ax.set_xlabel("Likes")
    ax.set_ylabel("Comments")
    ax.legend(fontsize=8)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ── Top Posts Table ──────────────────────────────────────────────────────────
st.subheader("🏆 Top 5 Posts by Engagement")
top5 = filtered.nlargest(5, "total_engagement")[
    ["topic", "hook_style", "content_category", "has_cta",
     "likes", "comments", "reposts", "total_engagement", "content_preview"]
].reset_index(drop=True)
top5.index += 1
top5["content_preview"] = top5["content_preview"].str[:100] + "..."
st.dataframe(top5, width="stretch")

st.markdown("---")

# ── Post Idea Generator ──────────────────────────────────────────────────────
st.subheader("💡 Post Idea Generator")
st.markdown("Select your niche and goal to get a post template based on real data insights.")

gen_col1, gen_col2, gen_col3 = st.columns(3)
with gen_col1:
    gen_niche = st.selectbox("Your Niche", df["topic"].unique())
with gen_col2:
    gen_goal = st.selectbox("Your Goal", ["Get Profile Views", "Show Expertise", "Get Job Referrals", "Build Community"])
with gen_col3:
    gen_hook = st.selectbox("Preferred Hook", ["personal-story", "hiring", "listicle", "question", "bold-statement"])

if st.button("Generate Post Template ✨"):
    templates = {
        "personal-story": f"""📌 **Personal Story Template** ({gen_niche})

I never thought I'd be working in {gen_niche}...

[Share a challenge you faced as a fresher]

Here's what I learned:
1. [Lesson 1]
2. [Lesson 2]
3. [Lesson 3]

If you're just starting out in {gen_niche}, remember: [encouraging closing line]

Drop a 🔥 if this resonates!""",

        "listicle": f"""📌 **Listicle Template** ({gen_niche})

5 things I wish I knew before starting in {gen_niche}:

1️⃣ [Tip 1]
2️⃣ [Tip 2]
3️⃣ [Tip 3]
4️⃣ [Tip 4]
5️⃣ [Tip 5]

Save this post for later 🔖
Which one surprised you most? Comment below 👇""",

        "question": f"""📌 **Question Hook Template** ({gen_niche})

How do freshers break into {gen_niche} with zero experience?

Here's the honest answer no one tells you:

[Your insight / experience]

[3-4 lines expanding on the idea]

What strategy worked for you? Share in the comments 👇""",

        "bold-statement": f"""📌 **Bold Statement Template** ({gen_niche})

🚀 {gen_niche} is the #1 skill for freshers in 2025.

Here's why most people still ignore it:

[Explain the gap / opportunity]

[Your take / experience]

Tag someone who needs to read this 👇""",

        "hiring": f"""📌 **Value Post Template** ({gen_niche})

🔍 Looking for opportunities in {gen_niche}?

Here's what top companies actually look for in freshers:

✅ [Skill 1]
✅ [Skill 2]
✅ [Skill 3]

DM me if you want resources to build these skills 📩"""
    }

    st.markdown("### 📝 Your Post Template")
    st.text_area("Copy and customize this:", templates.get(gen_hook, templates["personal-story"]), height=280)
    st.info("💡 Based on your data: personal-story and industry-insight posts get the highest engagement in your niches!")

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("LinkedIn Content Intelligence | AccuKnox Intern Project | Data: 29 manually verified posts across 3 niches")