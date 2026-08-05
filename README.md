# Task-1
100Hires assignment - Cursor, Claude Code, Codex setup

# Setup Report

## Tools Installed
- Cursor IDE
- Claude Code extension
- Codex extension
- GitHub account

## Steps Completed
- Installed Cursor IDE
- Added, installed, and logged into Claude Code and Codex extentions
- Created GitHub account and repository
- Cloned and opened repository in Cursor
- Created and updated the README.md file
- Tracked changes using Git
- Committed and pushed changes to GitHub

## Issues Encountered
- Initially unfamiliar with Cursor interface, so I was confused about where to add and install Claude Code and Codex extensions
- Unable to log in to Claude Code directly from Cursor at first due to authentication flow and requirements
- Difficulty during GitHub repository cloning process and connecting it to Cursor

## How I Solved It
- Explored Cursor features manually and checked different menus until found the extensions section
- Followed login steps carefully until successfully connecting Claude Code and Codex accounts
- Created Claude Code, GitHub account and repository, then retried the setup process
- Referenced YouTube tutorials and additional guidance to understand the steps workflow until it worked

---

# Task 2: AI-Powered SEO Content Production — Expert Research

This repository collects and analyzes recent content (1 LinkedIn post + 1 YouTube video per expert) from 10 practitioners 
working at the intersection of AI and SEO content production. The goal is to surface current, practitioner-level thinking 
(not just theory) on how AI is reshaping SEO, content production, and search visibility — as a foundation for a future playbook.

## What's in here

```
research/
  sources.md                 Master index of all 10 experts
  linkedin-posts/             1 file per expert: topic, content summary, key insights
  youtube-transcripts/        1 file per expert: topic, summary, key insights
  other/                      Supplementary notes
```

## Why these 10 experts

Each expert was selected because they **practice what they teach** — they run agencies, tools, or content systems that apply 
AI to SEO/content production directly, rather than only commenting on trends. Selection criteria:

- Active on both LinkedIn and YouTube (not a dormant or inactive account)
- Content specifically addresses AI's impact on SEO, search visibility, or
  content production (not general marketing)
- Evidence of hands-on practice (an agency, tool, or product), not just
  commentary

## The Experts

- **Julian Goldie** (CEO, Goldie Agency) — AI SEO Automation
- **Gael Breton** (Co-founder, Authority Hacker) — AI Operations & Systems
- **Mark Webster** (Co-founder, Authority Hacker) — AI Content & Writing
- **Matt Diggity** (Entrepreneur, Angel Investor) — Authority, E-E-A-T & AI Search
- **Nathan Gotch** (Co-founder & CEO, Rankability) — AI-assisted SEO strategy, content optimization, and topical authority
- **Mike King** (Founder of iPullRank | USA Today Top 10 SEO | 2X Search Marketer of the Year) — AI Search Visibility, Generative Engine Optimization (GEO/AEO) & Technical SEO
- **Aleyda Solis** (SEO & AI Search Consultant & Founder, Orainti. Co-Founder, Finchling. Founder of SEOFOMO) — International SEO Consultant specializing in AI Search Optimization (GEO/AEO), Topical Authority & Multi-Market SEO Strategy
- **Kevin Indig** (Growth Advisor) — Organic Growth & AI Search Strategy — bridging SEO, AI visibility, and off-property brand reputation
- **Mark Williams-Cook** (Agency Director at Candour and SaaS Founder) — AI Search Experimentation & SEO Tooling — data-driven testing on how LLMs actually work, query/intent research tools
- **Lily Ray** (Founder of Algorythmic) — AI Search Visibility & E-E-A-T Strategy — bridging traditional SEO fundamentals with GEO/AEO/LLMO

## Methodology

Data collection for this 10-expert sample was done **manually**: posts and video transcripts were read/watched and reviewed by hand, 
then structured into a consistent format (Topic / Summary / Key Insights) for comparability across sources.

This was a deliberate choice for a small, quality-controlled sample size. To scale this process to a larger number of experts, 
the next step would be automating retrieval (e.g. YouTube transcript APIs such as Supadata, LinkedIn post export tools) while 
keeping the curation and scoring step human-reviewed — automation handles collection, judgment stays manual.

The `generate_repo.py` script in this repo turns structured research data into the `research/` folder you see here, so re-running 
it (or extending it with new experts) doesn't require hand-editing markdown files one by one.

---

# Task 3: AI-Powered SEO Content Production — Playbook / SOP

Based on the expert research collected in Task 2, this playbook provides a structured 10-step SOP for AI-powered SEO content production, with citations from all 10 experts researched.

## What's in here

- [`playbook-new.md`](./playbook-new.md) — Full playbook including:
  - 10-step SOP with best practices & citations per step
  - Where experts disagree (3 examples)
  - What I rejected and why (2 ideas)
  - My original ideas (2 ideas)
  - Weaknesses of this playbook
  - Who I would NOT recommend following and why

## Last updated

August 5, 2026