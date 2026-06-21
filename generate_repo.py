#!/usr/bin/env python3
"""
generate_repo.py

Takes structured research data (collected manually from LinkedIn + YouTube)
and generates a GitHub-ready repository structure:

    research/sources.md
    research/linkedin-posts/<expert-slug>.md
    research/youtube-transcripts/<expert-slug>.md

Run: python3 generate_repo.py
"""

import os

OUTPUT_DIR = "repo"

EXPERTS = [
    {
        "slug": "julian-goldie",
        "name": "Julian Goldie",
        "category": "AI SEO Operators",
        "role": "CEO, Goldie Agency",
        "youtube_profile": "https://www.youtube.com/@JulianGoldieSEO",
        "linkedin_profile": "https://www.linkedin.com/in/juliangoldieseo/",
        "website": "https://juliangoldie.com/",
        "main_focus": "AI SEO Automation",
        "tags": ["#AISEO", "#AIAgents", "#ContentAutomation", "#AISearch", "#SEOAutomation"],
        "why_selected": "Julian Goldie actively shares practical insights on AI-powered SEO automation, AI agents, and content scaling. His content focuses on using AI tools to automate keyword research, content creation, and multi-channel content distribution, making him highly relevant to AI-powered SEO content production.",
        "youtube": {
            "title": "GLM 5.2 + Hermes Agent AI SEO is Powerful",
            "link": "https://youtu.be/tsQvuq18nyE?si=IpQjCRyrg87FRhxx",
            "date": "June 17, 2026",
            "topic": "AI-powered \u201cSEO Everywhere Engine\u201d (multi-platform SEO automation using AI agents)",
            "summary": "This video explains an AI-powered \u201cSEO Everywhere Engine\u201d, where multiple AI agents (powered by GLM 5.2 and Hermes system) work together to automate content creation and distribution across multiple platforms like Google, YouTube, and AI search. The system turns one keyword into multi-platform content using coordinated AI agents with quality control.",
            "key_insights": [
                "SEO is shifting from single-platform ranking to multi-platform visibility (\u201crank everywhere\u201d)",
                "AI agents can automate full content workflows (research \u2192 writing \u2192 video \u2192 publishing)",
                "Quality control is handled by a \u201cjudge\u201d agent in an iterative loop",
                "One keyword can generate an entire content ecosystem across multiple channels",
                "The goal is scalable content production, not just writing individual blog posts",
            ],
        },
        "linkedin": {
            "topic": "AI prompts for SEO opportunity discovery (lead magnet / content funnel)",
            "date": "June 20, 2026",
            "link": "https://www.linkedin.com/posts/juliangoldieseo_julian-goldie-seo-1-hour-ago-want-to-know-activity-7473994039885766657-lOH-",
            "content": "This LinkedIn post promotes a free guide containing 200+ AI prompts for SEO. The prompts are designed to help users find low-competition keywords, analyze competitors, generate content ideas, build internal links, and find backlink opportunities. The post mainly functions as a lead-generation funnel directing users to claim the resource.",
            "key_insights": [
                "The post is primarily a lead magnet, not educational content",
                "Focuses on using AI prompts for SEO opportunity discovery",
                "Covers multiple SEO workflows: keyword research, competitor analysis, content creation, internal linking, backlink outreach",
                "CTA is engagement-driven (\u201ccomment Yes to get access\u201d)",
                "Shows a common SaaS/SEO marketing tactic: value teaser \u2192 gated resource",
            ],
        },
    },
    {
        "slug": "gael-breton",
        "name": "Gael Breton",
        "category": "AI SEO Operators",
        "role": "Co-founder, Authority Hacker",
        "youtube_profile": "https://www.youtube.com/@AuthorityHackerPodcast",
        "linkedin_profile": "https://www.linkedin.com/in/gael-breton/",
        "website": "https://www.authorityhacker.com/",
        "main_focus": "AI Operations & Systems",
        "tags": ["#AIWorkflows", "#BusinessAutomation", "#ContentOperations", "#KnowledgeManagement", "#Productivity"],
        "why_selected": "Gael Breton provides valuable insights into AI-driven business operations, content workflows, and process automation. His experience helps demonstrate how AI can improve efficiency and scalability in content production systems.",
        "youtube": {
            "title": "What a Real AI Business Looks Like (No Hype)",
            "link": "https://youtu.be/JMbRFcQobHU?si=fOpc5Xvkg9KMrZBJ",
            "date": "June 10, 2026",
            "topic": "AI Workflow Automation for Content Production and Business Growth",
            "summary": "Gael Breton explains how AI can be used to automate internal business operations rather than just generate content. He demonstrates how AI tools, databases, and autonomous agents can handle repetitive work such as customer support, course creation, onboarding, data analysis, retention management, and operational workflows. The core idea is that businesses should use AI to eliminate low-value tasks while humans focus on strategy, expertise, and decision-making.",
            "key_insights": [
                "AI is most valuable for automating repetitive operational tasks rather than replacing human expertise",
                "One piece of content can be repurposed into multiple assets (notes, visuals, support materials) using AI",
                "Strong context and knowledge bases significantly improve AI output quality",
            ],
        },
        "linkedin": {
            "topic": "AI-Powered Website Development vs Traditional WordPress",
            "date": "April 23, 2026",
            "link": "https://www.linkedin.com/posts/gael-breton_your-business-website-costs-5k-and-6-weeks-activity-7452952555195682816-Fgro",
            "content": "Gael argues that modern AI-assisted website development tools can replace many traditional WordPress use cases. He explains that static websites built with modern frameworks and AI tools often achieve better performance, SEO, accessibility, and maintenance efficiency. While WordPress remains useful for large-scale multi-author publishing environments, he believes AI-powered development is now a more practical solution for many businesses.",
            "key_insights": [
                "AI tools significantly reduce the need for traditional WordPress plugins and development workflows",
                "Modern static websites can achieve strong SEO, performance, and accessibility without complex WordPress setups",
                "WordPress remains valuable mainly for large teams that require frequent content editing and publishing at scale",
            ],
        },
    },
    {
        "slug": "mark-webster",
        "name": "Mark Webster",
        "category": "AI SEO Operators",
        "role": "Co-founder, Authority Hacker",
        "youtube_profile": "https://www.youtube.com/@AuthorityHackerPodcast",
        "linkedin_profile": "https://www.linkedin.com/in/markwebster1/",
        "website": "https://www.authorityhacker.com/",
        "main_focus": "AI Content & Writing",
        "tags": ["#AIContent", "#ContentStrategy", "#AIWriting", "#ContentPersonalization", "#SEOContent"],
        "why_selected": "Mark Webster frequently discusses AI-assisted content creation and content personalization. His perspective is valuable for understanding how AI-generated content can be adapted to match human writing styles while maintaining content quality and authenticity.",
        "youtube": {
            "title": "What a Real AI Business Looks Like (No Hype)",
            "link": "https://youtu.be/JMbRFcQobHU?si=fOpc5Xvkg9KMrZBJ",
            "date": "June 10, 2026",
            "topic": "AI Workflow Automation for Content Production and Business Growth",
            "summary": "Co-hosted with Gael Breton. The episode explains how AI can be used to automate internal business operations rather than just generate content \u2014 covering AI tools, databases, and autonomous agents handling repetitive work such as customer support, course creation, onboarding, data analysis, retention management, and operational workflows. The core idea is that businesses should use AI to eliminate low-value tasks while humans focus on strategy, expertise, and decision-making.",
            "key_insights": [
                "AI is most valuable for automating repetitive operational tasks rather than replacing human expertise",
                "One piece of content can be repurposed into multiple assets (notes, visuals, support materials) using AI",
                "Strong context and knowledge bases significantly improve AI output quality",
            ],
            "note": "Same source video as Gael Breton's entry \u2014 the two co-host every Authority Hacker episode together.",
        },
        "linkedin": {
            "topic": "AI Content Personalization and Human-Like Writing",
            "date": "November 15, 2025",
            "link": "https://www.linkedin.com/posts/markwebster1_rip-to-the-em-dash-it-had-a-good-run-activity-7395387823337512960-94Bi",
            "content": "Mark Webster discusses how ChatGPT\u2019s personalization features have improved, allowing users to customize writing styles more effectively. He highlights how AI-generated content can now better match individual writing preferences, making it harder to identify content written by AI based on common patterns such as excessive use of em dashes.",
            "key_insights": [
                "ChatGPT\u2019s customization features now provide more consistent control over writing style",
                "AI-generated content is becoming increasingly difficult to distinguish from human-written content",
                "Personalization is becoming an important factor in creating authentic and brand-consistent AI content",
            ],
        },
    },
    {
        "slug": "matt-diggity",
        "name": "Matt Diggity",
        "category": "AI SEO Operators",
        "role": "Entrepreneur, Angel Investor",
        "youtube_profile": "https://www.youtube.com/@MattDiggity",
        "linkedin_profile": "https://www.linkedin.com/in/mattdiggityseo/",
        "website": "https://mattdiggity.com/",
        "main_focus": "Authority, E-E-A-T & AI Search",
        "tags": ["#AISEO", "#TechnicalSEO", "#DigitalPR", "#EEAT", "#BrandAuthority", "#EcommerceSEO", "#AISearch"],
        "why_selected": "Matt Diggity is a recognized SEO expert who focuses on authority building, digital PR, and AI search visibility. His content provides practical strategies for improving brand trust and visibility across both traditional search engines and AI-powered search platforms.",
        "youtube": {
            "title": "The Latest AI Search Loophole\u2026 Does It Actually Work?",
            "link": "https://youtu.be/fHuomy6gAOA?si=5aFKCkjOiQqBrObL",
            "date": "June 9, 2026",
            "topic": "Digital Public Relations for AI Search Visibility",
            "summary": "Matt Diggity explains how digital PR can improve a brand's visibility in AI search engines such as ChatGPT, Claude, and Google AI Overviews. He argues that AI systems rely heavily on trusted third-party sources, media coverage, and editorial mentions when generating recommendations. Using a client case study, he demonstrates how digital PR campaigns can increase AI citations, organic traffic, and business growth.",
            "key_insights": [
                "AI search engines rely heavily on trusted external sources, not just a company's website",
                "Digital PR helps brands gain visibility by securing mentions in authoritative media outlets",
                "Strong media coverage can increase AI citations, organic traffic, and lead generation",
            ],
        },
        "linkedin": {
            "topic": "Building Trust and AI Visibility in E-Commerce SEO",
            "date": "June 15, 2026",
            "link": "https://www.linkedin.com/posts/mattdiggityseo_how-we-outranked-the-original-manufacturer-ugcPost-7472295350175895554-3rUy",
            "content": "Matt Diggity shares a case study where his team outranked the original manufacturer in a highly trust-sensitive e-commerce niche. The strategy focused on improving brand consistency, aligning content with user intent, leveraging Reddit discussions, fixing keyword cannibalization, and strengthening E-E-A-T and Digital PR signals. These efforts increased organic traffic and significantly improved visibility in Google's AI Overviews.",
            "key_insights": [
                "Consistent brand messaging and trust signals are essential for both SEO performance and user confidence",
                "AI search visibility depends not only on website content but also on external discussions and community platforms such as Reddit",
                "Strong E-E-A-T signals and Digital PR help establish authority, making content more likely to rank in both traditional search and AI-generated results",
            ],
        },
    },
    {
        "slug": "nathan-gotch",
        "name": "Nathan Gotch",
        "category": "AI SEO Operators",
        "role": "Co-founder & CEO, Rankability",
        "youtube_profile": "https://www.youtube.com/@nathangotch",
        "linkedin_profile": "https://www.linkedin.com/in/nathangotch/",
        "website": "https://www.rankability.com/",
        "main_focus": "AI-assisted SEO strategy, content optimization, and topical authority",
        "tags": ["#AISEO", "#ContentOptimization", "#TopicalAuthority", "#SearchIntent", "#AEO", "#GEO", "#SEOStrategy", "#AgenticSystems"],
        "why_selected": "Nathan Gotch offers a strategic perspective on SEO in the AI era. His content emphasizes the importance of combining AI efficiency with human expertise, making his insights highly relevant for understanding the future of AI-assisted SEO.",
        "youtube": {
            "title": "Is SEO finally dead? New 2026 study",
            "link": "https://youtu.be/-Buvu-F0_ts?si=sEzoRdCoQwtGzpXV",
            "date": "June 18, 2026",
            "topic": "The Future of SEO in the AI Era",
            "summary": "Nathan Gotch explains how SEO is evolving as AI-powered search becomes more common. While traditional SEO demand is declining, businesses can remain competitive by adapting to AI-driven search models, focusing on visibility across AI platforms, and combining AI efficiency with human strategy.",
            "key_insights": [
                "SEO is evolving rather than disappearing, requiring adaptation to AI-driven search environments",
                "Businesses should expand beyond traditional SEO into AEO, GEO, and AI SEO strategies",
                "Human expertise and strategic decision-making remain essential despite advances in AI automation",
            ],
        },
        "linkedin": {
            "topic": "The Complexity of Modern SEO",
            "date": "June 16, 2026",
            "link": "https://www.linkedin.com/posts/nathangotch_seo-is-so-easy-now-you-just-need-to-share-7472611026111434752-qWzJ",
            "content": "Nathan Gotch challenges the idea that AI tools can completely replace SEO professionals. He highlights the many responsibilities involved in modern SEO, including keyword research, technical optimization, authority building, reputation management, experimentation, and adapting to constant changes in AI and search technology.",
            "key_insights": [
                "Effective SEO requires a combination of technical, strategic, and business skills",
                "AI tools can accelerate execution, but they do not replace critical thinking and decision-making",
                "Success in modern SEO depends on continuous learning and adaptation to changes in search and AI systems",
            ],
        },
    },
    {
        "slug": "mike-king",
        "name": "Mike King",
        "category": "AI SEO Strategists / Researchers",
        "role": "Founder of iPullRank | USA Today Top 10 SEO | 2X Search Marketer of the Year",
        "youtube_profile": "https://www.youtube.com/@iPullRankSEO",
        "linkedin_profile": "https://www.linkedin.com/in/michaelkingphilly/",
        "website": "https://ipullrank.com/",
        "main_focus": "AI Search Visibility, Generative Engine Optimization (GEO/AEO) & Technical SEO",
        "tags": ["#AISEO", "#GEO", "#AEO", "#AISearch", "#BrandVisibility", "#SEOStrategy", "#PersonalizedSearch", "#ContentStrategy"],
        "why_selected": "Mike King is one of the leading voices in AI search, entity-based SEO, and LLM optimization. His work helps explain how modern search systems and AI models process information, making him an important expert for understanding the technical side of AI-powered search visibility.",
        "youtube": {
            "title": "Your Inbox Might Be the Next AI Search Signal",
            "link": "https://youtu.be/JjPfPT37li0?si=x5rhOxXCj-lNFznY",
            "date": "June 12, 2026",
            "topic": "How Google's Personal Intelligence Influences AI Mode Brand Recommendations",
            "summary": "iPullRank's webinar breaks down an experiment testing whether personal data (Gmail, Photos) linked to Google's Personal Intelligence affects which brands AI Mode recommends. Gmail signals proved far more influential than photos, even surfacing fictional brands when mentioned in email, showing AI prioritizes personal context over public web verification. Web authority still matters, since Google continues citing public sources in AI answers.",
            "key_insights": [
                "Email/CRM communications are becoming a search visibility signal, not just public web authority",
                "How users phrase their prompts changes how much personal context shapes AI results",
                "SEO can no longer work in isolation; it now requires cross-team collaboration with email, lifecycle, and social marketing",
            ],
        },
        "linkedin": {
            "topic": "Why AI Search Needs a New Performance Scoreboard",
            "date": "June 16, 2026",
            "link": "https://www.linkedin.com/posts/michaelkingphilly_measurement-is-the-first-thing-generative-share-7472586053573378048-nAKG",
            "content": "Mike King argues generative AI has broken traditional SEO measurement, since AI Search synthesizes one answer instead of returning a ranked list. He frames classic search as a performance channel and AI Search as a brand channel, requiring a different measurement approach. Executives often misread the signal, blaming teams as rankings dip while AI-driven brand influence quietly grows.",
            "key_insights": [
                "A drop in classic rankings doesn't always mean declining performance; check AI visibility/citation metrics instead",
                "AI Search behaves like a brand channel, not a performance channel, demanding new KPIs",
                "The next ~24 months are a critical window to rebuild measurement before old metrics go fully dark",
            ],
        },
    },
    {
        "slug": "aleyda-solis",
        "name": "Aleyda Solis",
        "category": "AI SEO Strategists / Researchers",
        "role": "SEO & AI Search Consultant & Founder, Orainti. Co-Founder, Finchling. Founder of SEOFOMO",
        "youtube_profile": "https://www.youtube.com/@CrawlingMondaysbyAleyda",
        "linkedin_profile": "https://www.linkedin.com/in/aleyda/",
        "website": "https://www.aleydasolis.com/en/crawling-mondays-videos/",
        "main_focus": "International SEO Consultant specializing in AI Search Optimization (GEO/AEO), Topical Authority & Multi-Market SEO Strategy",
        "tags": ["#AISEO", "#GEO", "#AEO", "#TopicalAuthority", "#BrandAlignment", "#SEOStrategy", "#AISearchMeasurement", "#SEOFOMO"],
        "why_selected": "Aleyda Solis consistently shares actionable insights on SEO strategy, search trends, and industry developments. Her expertise helps connect traditional SEO best practices with emerging AI-driven search environments.",
        "youtube": {
            "title": "The top SEO tip for 2026 of +12 SEO specialists",
            "link": "https://youtu.be/al-FuoXXQCs?si=p0YKpoPHqc5nFWX0",
            "date": "December 20, 2025",
            "topic": "2026 SEO Prediction \u2014 Brand & Topical Alignment in the AI Search Era",
            "summary": "In this multi-expert roundup from Google Search Central Zurich, Aleyda shares her 2026 SEO prediction focused on brand and topical alignment. She stresses that every piece of content and SEO effort must stay consistent with brand identity while reinforcing authority through deep, comprehensive topical expertise.",
            "key_insights": [
                "Brand consistency across content and SEO efforts is becoming a real visibility factor, not just a branding nicety",
                "Topical authority means comprehensive subject expertise, not just scattered keyword coverage",
                "Her prediction sits alongside peers' 2026 trends (agentic web, proprietary data, schema) \u2014 signaling a shift toward holistic, context-driven SEO",
            ],
        },
        "linkedin": {
            "topic": "A 3-Layer Framework for AI Search Measurement & Diagnostics",
            "date": "June 19, 2026",
            "link": "https://www.linkedin.com/posts/aleyda_the-3-layer-ai-search-diagnostic-measurement-share-7473797352676536320-CVDp",
            "content": "Aleyda introduces a workbook based on her 3-Layer Framework for diagnosing and measuring AI Search performance, connecting presence, readiness, and business impact. Each layer maps an AI Search issue to specific metrics, calculation methods, and prioritized optimization actions.",
            "key_insights": [
                "AI Search measurement needs a structured, layered approach instead of tracking random metrics",
                "Presence metrics alone aren't enough \u2014 they must be tied to business impact to be actionable",
                "The framework includes \u201creadiness actions,\u201d helping teams know what to fix next, not just what to monitor",
            ],
        },
    },
    {
        "slug": "kevin-indig",
        "name": "Kevin Indig",
        "category": "AI SEO Strategists / Researchers",
        "role": "Growth Advisor",
        "youtube_profile": "https://www.youtube.com/@growth-memo/videos",
        "linkedin_profile": "https://www.linkedin.com/in/kevinindig/",
        "website": "https://www.growth-memo.com/",
        "main_focus": "Organic Growth & AI Search Strategy \u2014 bridging SEO, AI visibility, and off-property brand reputation",
        "tags": ["#AISEO", "#AISearch", "#GEO", "#AEO", "#GrowthMemo", "#BrandAuthority", "#OffPageSEO", "#SearchStrategy"],
        "why_selected": "Kevin Indig focuses on organic growth, search strategy, and AI search evolution. His data-driven approach provides valuable insights into how businesses can adapt their content strategies for AI-powered discovery and search experiences.",
        "youtube": {
            "title": "Visibility beats clicks",
            "link": "https://youtu.be/Har2UcMSNHA?si=BgLqmgbX_cxdHEHm",
            "date": "June 13, 2026",
            "topic": "AI Search Kills Clicks, But Not Purchase Intent",
            "summary": "Kevin cites Pew Research data showing AI Overviews cut click-through rates on traditional blue links by 50%, with only 1% of users clicking AI-cited sources \u2014 confirming these features aren't built to drive traffic. Yet he shares a client case where organic traffic dropped 50% YoY while conversions rose 20% in the same period, showing purchase intent hasn't disappeared, just shifted away from clicks.",
            "key_insights": [
                "AI Overviews structurally suppress click-through rates; this isn't a temporary dip, it's a redesign of how search drives traffic",
                "Citation clicks are negligible (~1%), meaning visibility in AI answers \u2260 traffic, and shouldn't be measured that way",
                "Falling traffic doesn't always mean falling business impact \u2014 conversions can rise even as clicks fall, since users still act on AI-surfaced brand mentions",
            ],
        },
        "linkedin": {
            "topic": "Why Off-Property Reputation Beats On-Page Optimization for AI Citations",
            "date": "June 15, 2026",
            "link": "https://www.linkedin.com/posts/kevinindig_two-brands-can-run-identical-on-page-optimization-share-7472341555127926784-La0z",
            "content": "Kevin argues that identical on-page SEO can still produce wildly different AI citation rates because AI reuses trust from external sources, not from a brand's own claims. Your own blog is one of the weakest trust signals; what publications, analysts, and competitors say about you carries far more weight. He frames on-page work as just one lever \u2014 the real differentiator is whether AI already trusts your brand through outside sources.",
            "key_insights": [
                "AI doesn't form a fresh opinion of your brand per query \u2014 it leans on pre-existing trust tied to the sources it pulls from",
                "Owned content (your blog) is a weak authority signal compared to third-party mentions",
                "Before optimizing on-page elements further, audit which sources AI cites in your space and whether they mention your brand at all",
            ],
        },
    },
    {
        "slug": "mark-williams-cook",
        "name": "Mark Williams-Cook",
        "category": "AI SEO Strategists / Researchers",
        "role": "Agency Director at Candour and SaaS Founder",
        "youtube_profile": "https://www.youtube.com/@mwcsearch",
        "linkedin_profile": "https://www.linkedin.com/in/markseo/",
        "website": "https://markwilliamscook.com/",
        "main_focus": "AI Search Experimentation & SEO Tooling \u2014 data-driven testing on how LLMs actually work, query/intent research tools",
        "tags": ["#AISEO", "#LLM", "#PromptEngineering", "#AISearch", "#SEOTools", "#QueryResearch", "#SEOExperiments", "#TechnicalSEO"],
        "why_selected": "Mark Williams-Cook regularly shares practical SEO experiments, search insights, and AI search observations. His content offers real-world evidence of how search behavior and optimization strategies are changing in the AI era.",
        "youtube": {
            "title": "Should you tell your LLM it's an 'expert' before prompting?",
            "link": "https://youtu.be/g5h-piquf_k?si=TuLl1-We-rAeCmM_",
            "date": "May 15, 2026",
            "topic": "Does Giving AI an \u201cExpert Persona\u201d Actually Improve Results?",
            "summary": "Mark breaks down whether role-prompting (e.g., \u201cact as a 20-year SEO expert\u201d) genuinely improves AI output by explaining how LLMs navigate token space based on training data probabilities. He finds it does slightly bias output toward more relevant training data, but warns it doesn't replicate real-world experience and can't prevent hallucination if the token sequence breaks down logically.",
            "key_insights": [
                "Role-prompting works by nudging the AI's path through token space, not by giving it genuine expertise or experience",
                "AI remains a text-prediction model regardless of persona \u2014 it can still hallucinate or err if the prompt logic doesn't hold",
                "Training data quirks (like offering tips or referencing dystopian novels) can shape AI behavior in ways the AI doesn't actually \u201cunderstand\u201d",
            ],
        },
        "linkedin": {
            "topic": "Why a \u201cNull Result\u201d in SEO/AI Testing Still Has Value",
            "date": "June 19, 2026",
            "link": "https://www.linkedin.com/posts/markseo_seo-activity-7473725011661357056-uU_e",
            "content": "Responding to criticism that his QueryFan tool's fan-out results look \u201calmost identical\u201d to the original prompt, Mark argues that even a null or uniform result is valuable data \u2014 it tells you what's not worth optimizing for. He frames this as core to the \u201cO\u201d (optimization) in SEO: knowing where not to spend time is as useful as knowing where to.",
            "key_insights": [
                "A \u201cboring\u201d or null test result isn't a failure \u2014 it's actionable information about where not to invest effort",
                "Identifying topics with low variety in AI fan-outs lets you reallocate focus to topics that actually show variation",
                "Rigorous testing/experimentation, not assumptions, should drive SEO/AI optimization decisions",
            ],
        },
    },
    {
        "slug": "lily-ray",
        "name": "Lily Ray",
        "category": "AI SEO Strategists / Researchers",
        "role": "Founder of Algorythmic",
        "youtube_profile": "https://www.youtube.com/@lilyray",
        "linkedin_profile": "https://www.linkedin.com/in/lily-ray-44755615/",
        "website": "https://lilyray.nyc/",
        "main_focus": "AI Search Visibility & E-E-A-T Strategy \u2014 bridging traditional SEO fundamentals with GEO/AEO/LLMO",
        "tags": ["#AISEO", "#GEO", "#AEO", "#LLMO", "#EEAT", "#AISearch", "#DigitalPR", "#SearchStrategy"],
        "why_selected": "Lily Ray is widely recognized for her expertise in E-E-A-T, Google algorithm updates, and trust signals. Her insights are valuable for understanding how authority, credibility, and content quality influence visibility in both traditional and AI-powered search results.",
        "youtube": {
            "title": "GEO, AEO, LLMO: Separating Fact from Fiction & How to Win in AI Search \u2014 Lily Ray at MozCon 2025",
            "link": "https://youtu.be/2nJkT8zOzcM?si=4HT83oUwJ9bAY7q_",
            "date": "November 11, 2025",
            "topic": "SEO's Evolution Into the AI Search Era (MozCon 2025)",
            "summary": "Lily debunks the \u201cSEO is dead\u201d narrative, framing GEO, AEO, and LLMO as evolutions of traditional SEO rather than replacements. She explains that LLMs rely on RAG, meaning they still depend on well-indexed, quality web content to generate accurate answers, and outlines new KPIs like branded impressions and AI share of voice.",
            "key_insights": [
                "LLMs need indexed, quality content to function (via RAG) \u2014 SEO fundamentals aren't obsolete, they're foundational to AI answers",
                "Winning in AI Search requires new KPIs: branded impressions, AI share of voice, and AI-driven traffic, not just rankings",
                "Multimodal content (video, audio, image) and digital PR on platforms like Reddit, YouTube, and Wikipedia matter more since LLMs pull from those sources",
            ],
        },
        "linkedin": {
            "topic": "Why Self-Promotional \u201cBest Of\u201d Listicles Backfire in AI Overviews",
            "date": "June 17, 2026",
            "link": "https://www.linkedin.com/posts/lily-ray-44755615_for-the-last-couple-of-years-the-easiest-share-7473139501825966080-FnsE",
            "content": "Lily's research across 100 B2B \u201cbest [category]\u201d queries found that brands citing themselves as #1 in their own listicle got cited as a source but excluded from the actual AI recommendation 69% of the time \u2014 with competitors named in their own article getting recommended instead. She argues Google has decoupled citation from recommendation, anchoring recommendations to real third-party authority rather than self-proclaimed rankings.",
            "key_insights": [
                "Being cited by AI \u2260 being recommended by AI \u2014 these are different, sometimes opposing, outcomes",
                "Self-promotional listicles can backfire, effectively building the case for named competitors instead of yourself",
                "AI Overviews are starting to flag categories \u201csaturated with self-proclaimed experts,\u201d signaling that recommendation \u2014 not citation \u2014 should be the real KPI to chase",
            ],
        },
    },
]


def md_list(items):
    return "\n".join(f"- {item}" for item in items)


def write_youtube_file(expert):
    yt = expert["youtube"]
    note = f"\n> **Note:** {yt['note']}\n" if "note" in yt else ""
    content = f"""# {expert['name']} — YouTube

**Channel:** {expert['youtube_profile']}
{note}
## {yt['title']}

- **Link:** {yt['link']}
- **Date posted:** {yt['date']}
- **Date reviewed:** June 21, 2026

**Topic:** {yt['topic']}

**Summary:**
{yt['summary']}

**Key Insights:**
{md_list(yt['key_insights'])}
"""
    path = os.path.join(OUTPUT_DIR, "research", "youtube-transcripts", f"{expert['slug']}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def write_linkedin_file(expert):
    li = expert["linkedin"]
    content = f"""# {expert['name']} — LinkedIn

**Profile:** {expert['linkedin_profile']}

## {li['topic']}

- **Link:** {li['link']}
- **Date posted:** {li['date']}
- **Date reviewed:** June 21, 2026

**Content:**
{li['content']}

**Key Insights:**
{md_list(li['key_insights'])}
"""
    path = os.path.join(OUTPUT_DIR, "research", "linkedin-posts", f"{expert['slug']}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def write_sources_md():
    by_category = {}
    for e in EXPERTS:
        by_category.setdefault(e["category"], []).append(e)

    lines = [
        "# Sources",
        "",
        "Master index of all experts reviewed for this research. Each row links out to",
        "the full breakdown stored in `linkedin-posts/` and `youtube-transcripts/`.",
        "",
    ]

    for category, experts in by_category.items():
        lines.append(f"## {category}")
        lines.append("")
        lines.append("| # | Expert | Role | LinkedIn | YouTube | Website | Main Focus | Reviewed |")
        lines.append("|---|---|---|---|---|---|---|---|")
        for i, e in enumerate(experts, 1):
            lines.append(
                f"| {i} | {e['name']} | {e['role']} | "
                f"[Profile]({e['linkedin_profile']}) | [Channel]({e['youtube_profile']}) | "
                f"[Site]({e['website']}) | {e['main_focus']} | June 21, 2026 |"
            )
        lines.append("")

    path = os.path.join(OUTPUT_DIR, "research", "sources.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def write_readme():
    expert_bullets = "\n".join(
        f"- **{e['name']}** ({e['role']}) \u2014 {e['main_focus']}" for e in EXPERTS
    )
    content = f"""# AI-Powered SEO Content Production \u2014 Expert Research

This repository collects and analyzes recent content (1 LinkedIn post + 1 YouTube
video per expert) from 10 practitioners working at the intersection of AI and SEO
content production. The goal is to surface current, practitioner-level thinking
(not just theory) on how AI is reshaping SEO, content production, and search
visibility \u2014 as a foundation for a future playbook.

## What's in here

```
research/
  sources.md                 Master index of all 10 experts
  linkedin-posts/             1 file per expert: topic, content summary, key insights
  youtube-transcripts/        1 file per expert: topic, summary, key insights
  other/                      Supplementary notes
```

## Why these 10 experts

Each expert was selected because they **practice what they teach** \u2014 they run
agencies, tools, or content systems that apply AI to SEO/content production
directly, rather than only commenting on trends. Selection criteria:

- Active on both LinkedIn and YouTube (not a dormant or inactive account)
- Content specifically addresses AI's impact on SEO, search visibility, or
  content production (not general marketing)
- Evidence of hands-on practice (an agency, tool, or product), not just
  commentary

{expert_bullets}

## Methodology

Data collection for this 10-expert sample was done **manually**: posts and
video transcripts were read/watched and reviewed by hand, then structured into
a consistent format (Topic / Summary / Key Insights) for comparability across
sources.

This was a deliberate choice for a small, quality-controlled sample size. To
scale this process to a larger number of experts, the next step would be
automating retrieval (e.g. YouTube transcript APIs such as Supadata, LinkedIn
post export tools) while keeping the curation and scoring step human-reviewed
\u2014 automation handles collection, judgment stays manual.

The `generate_repo.py` script in this repo turns structured research data into
the `research/` folder you see here, so re-running it (or extending it with
new experts) doesn't require hand-editing markdown files one by one.

## Last updated

June 21, 2026
"""
    path = os.path.join(OUTPUT_DIR, "README.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def write_other_placeholder():
    path = os.path.join(OUTPUT_DIR, "research", "other", ".gitkeep")
    with open(path, "w", encoding="utf-8") as f:
        f.write("")


def main():
    os.makedirs(os.path.join(OUTPUT_DIR, "research", "linkedin-posts"), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DIR, "research", "youtube-transcripts"), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DIR, "research", "other"), exist_ok=True)

    for expert in EXPERTS:
        write_youtube_file(expert)
        write_linkedin_file(expert)

    write_sources_md()
    write_readme()
    write_other_placeholder()

    print(f"Generated {len(EXPERTS) * 2 + 2} files under '{OUTPUT_DIR}/'")


if __name__ == "__main__":
    main()
