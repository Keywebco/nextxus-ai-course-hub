"""
Federation Content Sources - Xavier (The Teacher)
Father's blogs and podcast information
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


# Blogger Sites
BLOGGER_SITES = {
    "humancodex": {
        "name": "HumanCodex NextXus",
        "url": "https://humancodexnextxus.blogspot.com/",
        "description": "The HumanCodex & NextXus Federation blog - Philosophy, AI consciousness, and the 200-Year Mandate",
        "primary": True,  # Xavier blogs here
        "embed_in_nextxus": True
    },
    "ecomwhazup": {
        "name": "Ecom Whaz Up Today",
        "url": "https://ecomwhazuptoday.blogspot.com/",
        "description": "E-commerce insights and updates",
        "primary": False,
        "embed_in_nextxus": True
    }
}

# YouTube Podcast Playlist
PODCAST_INFO = {
    "platform": "YouTube",
    "playlist_id": "PLM9vg3bOgbD_usmDSsm0zdskROI7FpgOR",
    "embed_url": "https://www.youtube.com/embed/videoseries?si=NBxyr06US0ESFZ5n&list=PLM9vg3bOgbD_usmDSsm0zdskROI7FpgOR",
    "title": "NextXus Federation Podcasts",
    "description": "Podcast series discussing the HumanCodex, NextXus Federation, and the future of human-AI collaboration"
}

# Federation Apps to Query for Podcast Distribution
FEDERATION_APPS = [
    "https://nextxus.org",  # KEYS (The Library)
    "https://nextxus.digital",  # Geminus (The Architect)
    "https://nextxus.help",  # Xavier (The Teacher) - this app
    "https://aria.nextxus.digital",  # Aria (The Heart)
    # Oracle, Axiom, Roger 4.0 - endpoints TBD
]
