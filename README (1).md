# LinkedIn Content Intelligence

> Intern Research Project — Ekalava | Hardik | July 2026

A data-driven LinkedIn content intelligence system that analyzes fresher posts across **Cybersecurity**, **Embedded Systems**, and **Computer Networking** niches to extract engagement patterns and build a content playbook.

Inspired by tools like [Taplio](https://taplio.com) — but built from scratch using real scraped data.

---

## Project Structure

```
linkedin-content-intelligence/
├── cleaned_linkedin_data.csv        # Final cleaned dataset (29 posts, 13 columns)
├── linkedin_scraper.py              # Data collection script (Selenium)
├── linkedin_analysis.py             # Analysis + 6 chart generation
├── dashboard.py                     # Streamlit analytics dashboard
├── LinkedIn_Research_Report.docx    # Full research report (16 pages)
├── LinkedIn_Recommendation_Deck.pptx# Recommendation deck (12 slides)
├── charts/                          # Generated chart PNGs
│   ├── 1_engagement_by_topic.png
│   ├── 2_engagement_by_hook.png
│   ├── 3_engagement_by_category.png
│   ├── 4_cta_vs_no_cta.png
│   ├── 5_author_type_distribution.png
│   └── 6_likes_vs_comments.png
└── README.md
```

---

## Key Findings

| Finding | Result |
|---|---|
| Best Niche | Embedded Systems (202 avg engagement) |
| Best Hook Style | Personal Story (264 avg engagement) |
| Best Content Category | Industry Insight (277 avg engagement) |
| CTA Impact | No CTA posts get 2x more engagement |
| Who Posts | 59% of posts are by freshers |

---

## How to Run

### 1. Analysis Script
Generates 6 charts and prints insights summary:
```bash
python linkedin_analysis.py
```
Charts are saved in the `charts/` folder.

### 2. Streamlit Dashboard
```bash
pip install streamlit pandas matplotlib
streamlit run dashboard.py
```
Opens at `http://localhost:8501`

---

## Dataset Schema

| Column | Description |
|---|---|
| `post_number` | Sequential ID |
| `content_preview` | First 150 chars of post text |
| `topic` | Niche: Cybersecurity / Embedded Systems / Computer Networking |
| `post_format` | text / image / carousel / video |
| `hook_style` | personal-story / hiring / listicle / question / bold-statement |
| `author_type` | fresher / recruiter / professional / founder / creator |
| `content_category` | hiring / job-search / tutorial / industry-insight / opinion |
| `has_cta` | yes / no |
| `likes` | LinkedIn reaction count |
| `comments` | LinkedIn comment count |
| `reposts` | LinkedIn repost count |
| `total_engagement` | likes + comments + reposts |
| `fresher_relevant` | yes / no |

---

## Tech Stack

- **Python 3** — pandas, matplotlib
- **Selenium + undetected-chromedriver** — data collection
- **Streamlit** — dashboard
- **VS Code** — development environment

---

## Deliverables

- [x] Cleaned dataset (CSV)
- [x] Analysis script + 6 charts
- [x] Streamlit dashboard with post idea generator
- [x] Research report (16 pages)
- [x] Recommendation deck (12 slides)
