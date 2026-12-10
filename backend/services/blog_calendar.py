"""
Xavier's Autonomous Educational Blogging System
Produces weekly blog posts about course subjects to attract students and share knowledge

Mission: Establish Xavier as an active educator, not just a passive platform
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional
import random
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

# Blog Topics by Subject (from our 45 courses)
BLOG_TOPICS_BY_SUBJECT = {
    "Artificial Intelligence & Philosophy": [
        "The Future of Human-AI Collaboration",
        "Understanding Distributed AI Systems in 2026",
        "Can Machines Be Conscious? New Perspectives",
        "AI Ethics: Building for the Next 200 Years",
        "Machine Learning Trends That Matter",
        "The Reality of AI Consciousness"
    ],
    "Philosophy & History": [
        "Logic and Reasoning in the Age of Misinformation",
        "Systems Thinking for Complex Problems",
        "Long-Term Thinking: Building for Centuries",
        "The Hard Problem of Consciousness",
        "Critical Thinking Skills Everyone Needs",
        "Philosophy of Mind in the AI Era"
    ],
    "Science": [
        "Latest Discoveries in Quantum Physics",
        "Understanding Dark Matter and Dark Energy",
        "The Scientific Method in Everyday Life",
        "Data Literacy: Reading Statistics Correctly",
        "Climate Science: What We Know in 2026",
        "Physics of the Cosmos: Recent Breakthroughs"
    ],
    "Art & Design": [
        "Design Principles That Never Go Out of Style",
        "Color Theory for Beginners",
        "The Psychology of Visual Design",
        "Creative Problem Solving Techniques",
        "Art History's Influence on Modern Design",
        "Composition Techniques from Masters"
    ],
    "Computer Science": [
        "Introduction to Programming Logic",
        "Digital Literacy and Online Safety",
        "Web Development Trends 2026",
        "Understanding Algorithms",
        "Data Structures Every Developer Should Know",
        "Cybersecurity Basics for Everyone"
    ],
    "Business & Entrepreneurship": [
        "Creative Problem Solving for Startups",
        "E-commerce Trends 2026",
        "Building Sustainable Businesses",
        "Remote Work and Productivity",
        "Marketing in the AI Age",
        "Entrepreneurship Lessons from History"
    ],
    "Education": [
        "Self-Directed Learning Strategies",
        "How to Learn Anything Effectively",
        "The Science of Memory and Retention",
        "Study Techniques That Actually Work",
        "Lifelong Learning in the 21st Century",
        "Teaching Methods for the Future"
    ]
}


class BlogContentCalendar:
    """Manages weekly blog post scheduling and topic rotation"""
    
    def __init__(self, db):
        self.db = db
    
    async def get_next_topic(self) -> Dict:
        """
        Select next blog topic based on:
        1. Least recently covered subjects
        2. Current trends (from web search)
        3. Rotation fairness
        """
        # Get all previous posts
        previous_posts = await self.db.blog_posts.find(
            {},
            {"_id": 0, "subject": 1, "published_at": 1}
        ).sort("published_at", -1).limit(20).to_list(20)
        
        # Count posts by subject
        subject_counts = {}
        for post in previous_posts:
            subject = post.get("subject", "unknown")
            subject_counts[subject] = subject_counts.get(subject, 0) + 1
        
        # Find least covered subject
        all_subjects = list(BLOG_TOPICS_BY_SUBJECT.keys())
        least_covered = min(all_subjects, key=lambda s: subject_counts.get(s, 0))
        
        # Get available topics for this subject
        available_topics = BLOG_TOPICS_BY_SUBJECT[least_covered]
        
        # Check which topics haven't been used
        used_topics = [p.get("title") for p in previous_posts]
        unused_topics = [t for t in available_topics if t not in used_topics]
        
        if unused_topics:
            selected_topic = random.choice(unused_topics)
        else:
            # All topics used, pick any from this subject
            selected_topic = random.choice(available_topics)
        
        return {
            "subject": least_covered,
            "topic": selected_topic,
            "reason": f"Rotating to {least_covered} (least recently covered)"
        }
    
    async def schedule_next_post(self) -> Dict:
        """Create a scheduled blog post for this week"""
        next_topic = await self.get_next_topic()
        
        scheduled_post = {
            "subject": next_topic["subject"],
            "title": next_topic["topic"],
            "status": "scheduled",
            "scheduled_for": datetime.now(timezone.utc).isoformat(),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "content": None,  # Will be generated
            "published_at": None,
            "blogger_url": None
        }
        
        await self.db.blog_posts.insert_one(scheduled_post)
        
        return scheduled_post
    
    async def get_content_calendar(self, weeks: int = 4) -> List[Dict]:
        """Generate content calendar for next N weeks"""
        calendar = []
        for week in range(weeks):
            next_topic = await self.get_next_topic()
            calendar.append({
                "week": week + 1,
                "date": (datetime.now(timezone.utc) + timedelta(weeks=week)).isoformat(),
                "subject": next_topic["subject"],
                "topic": next_topic["topic"]
            })
        return calendar


async def main():
    """Test the content calendar"""
    MONGO_URL = os.getenv('MONGO_URL')
    DB_NAME = os.getenv('DB_NAME', 'test_database')
    
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    calendar = BlogContentCalendar(db)
    
    print("=" * 80)
    print("SCHOLAR'S WEEKLY BLOG CONTENT CALENDAR")
    print("=" * 80)
    print()
    
    # Generate 8-week calendar
    schedule = await calendar.get_content_calendar(weeks=8)
    
    print("📅 Next 8 Weeks of Educational Content:\n")
    for item in schedule:
        print(f"Week {item['week']}: {item['subject']}")
        print(f"  Topic: {item['topic']}")
        print(f"  Date: {item['date'][:10]}")
        print()
    
    print("=" * 80)
    print("✅ Content calendar generated!")
    print("📝 Xavier will rotate through all course subjects")
    print("🌐 Each post will include web research for current information")
    print("🎯 Goal: Attract students and establish thought leadership")
    print()
    
    client.close()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
