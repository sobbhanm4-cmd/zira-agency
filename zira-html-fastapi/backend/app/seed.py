from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Package, Post, Project, Service, Stat


SERVICES = [
    {
        "title": "Brand Analysis",
        "slug": "brand-analysis",
        "short_description": "Deep research and strategy",
        "description": "We study your positioning, audience, competitors and market signals to build a practical, data-led brand roadmap.",
        "icon": "search-chart",
        "order": 1,
    },
    {
        "title": "Website Design",
        "slug": "website-design",
        "short_description": "Modern, fast and conversion-focused",
        "description": "High-performance websites that reflect your authority, guide visitors clearly and turn attention into qualified demand.",
        "icon": "monitor",
        "order": 2,
    },
    {
        "title": "Blog & Content",
        "slug": "blog-content",
        "short_description": "SEO-optimized content structure",
        "description": "A content system built around useful ideas, strong editorial direction and discoverable long-form assets.",
        "icon": "file-pen",
        "order": 3,
    },
    {
        "title": "SEO & Growth",
        "slug": "seo-growth",
        "short_description": "Rank higher, get discovered",
        "description": "Technical SEO, content architecture and measurable growth experiments designed to compound over time.",
        "icon": "chart-no-axes-combined",
        "order": 4,
    },
    {
        "title": "Video Editing",
        "slug": "video-editing",
        "short_description": "Professional editing that converts",
        "description": "Short-form and long-form edits with sharp pacing, strong narrative flow and platform-native delivery.",
        "icon": "clapperboard",
        "order": 5,
    },
    {
        "title": "Content Creation",
        "slug": "content-creation",
        "short_description": "Content that builds authority",
        "description": "A repeatable production engine for visual, written and social assets that keeps your brand visible and consistent.",
        "icon": "pen-tool",
        "order": 6,
    },
    {
        "title": "Banner Design",
        "slug": "banner-design",
        "short_description": "Eye-catching visuals that perform",
        "description": "Campaign graphics, thumbnails, social banners and ad creative that stay aligned with the larger brand system.",
        "icon": "image",
        "order": 7,
    },
]

PACKAGES = [
    {
        "name": "Starter",
        "tagline": "Build Your Foundation",
        "description": "Perfect for authors and founders beginning a focused brand journey.",
        "price": 1999,
        "features": [
            "Brand Analysis (Basic)",
            "Website Design (Up to 5 Pages)",
            "Blog Setup (Up to 10 Posts)",
            "SEO Basic",
            "Content Creation (4 Posts)",
            "Video Editing (2 Videos)",
            "Banner Design (5 Banners)",
        ],
        "popular": False,
        "order": 1,
    },
    {
        "name": "Growth",
        "tagline": "Scale Your Brand",
        "description": "Everything you need to grow audience, authority and conversion.",
        "price": 3499,
        "features": [
            "Brand Analysis (Advanced)",
            "Website Design (Up to 10 Pages)",
            "Blog & Content (Up to 20 Posts)",
            "SEO Advanced",
            "Content Creation (12 Posts)",
            "Video Editing (6 Videos)",
            "Banner Design (15 Banners)",
            "Monthly Performance Report",
        ],
        "popular": True,
        "order": 2,
    },
    {
        "name": "Iconic",
        "tagline": "Become Unstoppable",
        "description": "A complete brand operating system for ambitious personal brands.",
        "price": 5499,
        "features": [
            "Brand Analysis (Deep & Complete)",
            "Website Design (Unlimited Pages)",
            "Blog & Content (Up to 40 Posts)",
            "SEO Premium + Link Building",
            "Content Creation (24 Posts)",
            "Video Editing (12 Videos)",
            "Banner Design (30 Banners)",
            "Strategy Call & Growth Plan",
            "Priority Support",
        ],
        "popular": False,
        "order": 3,
    },
]

PROJECTS = [
    {
        "title": "Bestselling Author",
        "slug": "bestselling-author",
        "category": "Authors",
        "client_type": "Author",
        "summary": "From unknown to best-selling through a clear brand system, launch website and content engine.",
        "image": "/assets/images/work-author.svg",
        "metrics": [
            {"value": "+1,240%", "label": "Website Traffic"},
            {"value": "+3.8X", "label": "Book Sales"},
            {"value": "+285K", "label": "Social Reach"},
        ],
        "featured": True,
        "order": 1,
    },
    {
        "title": "Tech Startup Founder",
        "slug": "tech-startup-founder",
        "category": "CEOs & Founders",
        "client_type": "Founder & CEO",
        "summary": "Built authority, a high-converting website and an investor-ready content system.",
        "image": "/assets/images/work-founder.svg",
        "metrics": [
            {"value": "+950%", "label": "Organic Traffic"},
            {"value": "+4.2X", "label": "Lead Generation"},
            {"value": "+170%", "label": "Brand Mentions"},
        ],
        "featured": True,
        "order": 2,
    },
    {
        "title": "CEO & Keynote Speaker",
        "slug": "ceo-keynote-speaker",
        "category": "Personal Brands",
        "client_type": "Personal Brand",
        "summary": "Positioned an executive as a visible thought leader with a content-led website and speaking funnel.",
        "image": "/assets/images/work-speaker.svg",
        "metrics": [
            {"value": "+680%", "label": "LinkedIn Growth"},
            {"value": "+2.9X", "label": "Speaking Inquiries"},
            {"value": "+310%", "label": "Email Subscribers"},
        ],
        "featured": True,
        "order": 3,
    },
    {
        "title": "Athlete & Influencer",
        "slug": "athlete-influencer",
        "category": "Content & Video",
        "client_type": "Athlete & Personal Brand",
        "summary": "A full visual reset, short-form content system and performance campaign for a growing athlete brand.",
        "image": "/assets/images/work-athlete.svg",
        "metrics": [
            {"value": "+1.6M", "label": "Video Views"},
            {"value": "+5.1X", "label": "Engagement"},
            {"value": "+420%", "label": "Collaborations"},
        ],
        "featured": True,
        "order": 4,
    },
    {
        "title": "SaaS Growth Redesign",
        "slug": "saas-growth-redesign",
        "category": "Websites",
        "client_type": "SaaS Brand",
        "summary": "A product-led website redesign with clearer positioning and a tighter conversion journey.",
        "image": "/assets/images/work-founder.svg",
        "metrics": [
            {"value": "+78%", "label": "Demo Requests"},
            {"value": "-31%", "label": "Bounce Rate"},
            {"value": "+2.4X", "label": "Activation"},
        ],
        "featured": False,
        "order": 5,
    },
    {
        "title": "Search Authority Engine",
        "slug": "search-authority-engine",
        "category": "SEO & Growth",
        "client_type": "Consulting Firm",
        "summary": "A technical SEO and editorial program that built a steady pipeline from organic search.",
        "image": "/assets/images/work-athlete.svg",
        "metrics": [
            {"value": "+412%", "label": "Organic Sessions"},
            {"value": "38", "label": "Top-3 Keywords"},
            {"value": "+64%", "label": "Qualified Leads"},
        ],
        "featured": False,
        "order": 6,
    },
]

POSTS = [
    {
        "title": "The 1 to 50 Blueprint: How We Scale Personal Brands to Iconic Status",
        "slug": "one-to-fifty-blueprint",
        "excerpt": "The roadmap we use to move founders, authors and CEOs from visibility to durable authority.",
        "content": """A personal brand grows when positioning, proof and distribution reinforce one another. The first phase is diagnostic: clarify the audience, identify the strongest point of view and understand where existing attention is being lost.\n\nThe second phase turns that insight into a system. The website becomes the central source of truth, content earns attention, and search builds discoverability. Each channel has a defined role instead of operating as a collection of disconnected tactics.\n\nThe final phase is disciplined iteration. We track what attracts the right audience, what converts and which ideas create repeatable momentum. The goal is not a temporary spike. It is a brand engine that keeps improving.""",
        "category": "Brand Strategy",
        "image": "/assets/images/blog-feature.svg",
        "author": "Zira Team",
        "published_at": datetime(2024, 5, 24),
        "reading_time": 8,
        "featured": True,
    },
    {
        "title": "Personal Branding vs Company Branding: What's the Difference?",
        "slug": "personal-vs-company-branding",
        "excerpt": "How the two systems differ, where they overlap and when each deserves priority.",
        "content": """A company brand is designed to outlast individuals. A personal brand, by contrast, is built around a person's judgment, reputation and visible expertise. The distinction affects voice, content and how trust is earned.\n\nThe strongest strategies often connect the two. A founder can create trust at human speed while the company builds institutional proof. The relationship should be deliberate, not accidental.""",
        "category": "Brand Strategy",
        "image": "/assets/images/blog-chess.svg",
        "author": "Zira Team",
        "published_at": datetime(2024, 5, 18),
        "reading_time": 6,
        "featured": False,
    },
    {
        "title": "SEO for Personal Brands: Rank Higher, Get Found, Build Authority",
        "slug": "seo-for-personal-brands",
        "excerpt": "A practical approach to search that turns expertise into compounding visibility.",
        "content": """Search works best when it is treated as an editorial discipline rather than a list of tricks. Start with the questions your audience already asks, then build useful pages that answer those questions with clarity and evidence.\n\nTechnical foundations still matter: fast pages, clean information architecture and descriptive metadata. Yet sustainable ranking usually comes from relevance, consistency and a distinct point of view.""",
        "category": "SEO & Growth",
        "image": "/assets/images/blog-laptop.svg",
        "author": "Zira Team",
        "published_at": datetime(2024, 5, 12),
        "reading_time": 7,
        "featured": False,
    },
    {
        "title": "The Power of Video Content for Personal Brands",
        "slug": "power-of-video-content",
        "excerpt": "Why video builds familiarity quickly and how to produce it without losing strategic focus.",
        "content": """Video compresses several trust signals into one format: voice, presence, expertise and emotion. That makes it especially useful for personal brands.\n\nThe best systems do not chase every format. They establish a small set of repeatable structures, capture ideas efficiently and edit each piece for the platform where it will live.""",
        "category": "Content & Video",
        "image": "/assets/images/blog-video.svg",
        "author": "Zira Team",
        "published_at": datetime(2024, 5, 6),
        "reading_time": 7,
        "featured": False,
    },
    {
        "title": "Website Must-Haves for Personal Brands",
        "slug": "website-must-haves",
        "excerpt": "The pages, proof and conversion paths that make a personal-brand website useful.",
        "content": """A strong personal-brand website should explain who you help, what you believe and why your work deserves attention. Visitors should not need to decode the offer.\n\nThe essentials are simple: a focused homepage, a credible about page, selected work, useful insights and one clear next action. Everything else should support those decisions.""",
        "category": "Web Design",
        "image": "/assets/images/blog-laptop.svg",
        "author": "Zira Team",
        "published_at": datetime(2024, 5, 15),
        "reading_time": 5,
        "featured": False,
    },
]

STATS = [
    {"label": "Projects Completed", "value": "150+", "detail": "Across industries", "icon": "briefcase", "order": 1},
    {"label": "Average Growth", "value": "3.7X", "detail": "For our clients", "icon": "chart", "order": 2},
    {"label": "Client Satisfaction", "value": "98%", "detail": "Long-term partnerships", "icon": "users", "order": 3},
    {"label": "Brands Scaled", "value": "50+", "detail": "To 50 and beyond", "icon": "trophy", "order": 4},
    {"label": "Countries Served", "value": "10+", "detail": "Global impact", "icon": "globe", "order": 5},
]


def seed_database(db: Session) -> None:
    if db.scalar(select(Service.id).limit(1)) is None:
        db.add_all([Service(**item) for item in SERVICES])
    if db.scalar(select(Package.id).limit(1)) is None:
        db.add_all([Package(**item) for item in PACKAGES])
    if db.scalar(select(Project.id).limit(1)) is None:
        db.add_all([Project(**item) for item in PROJECTS])
    if db.scalar(select(Post.id).limit(1)) is None:
        db.add_all([Post(**item) for item in POSTS])
    if db.scalar(select(Stat.id).limit(1)) is None:
        db.add_all([Stat(**item) for item in STATS])
    db.commit()
