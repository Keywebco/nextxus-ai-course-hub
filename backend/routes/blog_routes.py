"""
Weekly Blog Automation Routes - Xavier (The Teacher)
Manages autonomous educational blogging system
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional, List
import logging
from datetime import datetime, timezone

from services.blog_calendar import BlogContentCalendar, BLOG_TOPICS_BY_SUBJECT
from services.blog_writer import EducationalBlogWriter

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/blog", tags=["educational-blog"])

# Database reference
db = None


def init_blog_routes_db(database):
    """Initialize database for blog routes"""
    global db
    db = database


# ==================== MODELS ====================

class BlogPostRequest(BaseModel):
    topic: Optional[str] = None
    subject: Optional[str] = None
    auto_research: bool = True


class BlogPostResponse(BaseModel):
    post_id: str
    title: str
    subject: str
    excerpt: str
    status: str
    created_at: str


# ==================== ROUTES ====================

@router.get("/calendar")
async def get_content_calendar(weeks: int = 8):
    """
    Get Xavier's content calendar for next N weeks
    Shows what educational topics will be covered
    """
    if db is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    
    calendar = BlogContentCalendar(db)
    schedule = await calendar.get_content_calendar(weeks=weeks)
    
    return {
        "calendar": schedule,
        "total_weeks": weeks,
        "subjects_covered": list(BLOG_TOPICS_BY_SUBJECT.keys()),
        "strategy": "Rotating through all course subjects to establish thought leadership"
    }


@router.get("/topics")
async def get_available_topics():
    """Get all available blog topics organized by subject"""
    return {
        "topics_by_subject": BLOG_TOPICS_BY_SUBJECT,
        "total_subjects": len(BLOG_TOPICS_BY_SUBJECT),
        "total_topics": sum(len(topics) for topics in BLOG_TOPICS_BY_SUBJECT.values()),
        "strategy": "Xavier covers all these topics in rotation"
    }


@router.post("/generate", response_model=BlogPostResponse)
async def generate_blog_post(
    request: BlogPostRequest,
    background_tasks: BackgroundTasks
):
    """
    Generate a new educational blog post
    
    If topic/subject not specified, automatically selects next in rotation
    """
    if db is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    
    try:
        calendar = BlogContentCalendar(db)
        writer = EducationalBlogWriter()
        
        # Determine topic
        if not request.topic or not request.subject:
            next_topic = await calendar.get_next_topic()
            topic = next_topic["topic"]
            subject = next_topic["subject"]
        else:
            topic = request.topic
            subject = request.subject
        
        # Research current information
        research = None
        if request.auto_research:
            logger.info(f"Researching: {topic}")
            research = await writer.research_topic(topic, subject)
        
        # Generate blog post
        logger.info(f"Generating blog post: {topic}")
        post_data = await writer.generate_blog_post(topic, subject, research)
        
        # Save to database
        blog_post = {
            "post_id": f"post_{datetime.now(timezone.utc).timestamp()}",
            "title": post_data["title"],
            "subject": subject,
            "topic": topic,
            "content": post_data["content"],
            "excerpt": post_data["excerpt"],
            "tags": post_data["tags"],
            "status": "draft",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "published_at": None,
            "blogger_url": None,
            "research_included": research is not None
        }
        
        await db.blog_posts.insert_one(blog_post)
        
        logger.info(f"Blog post created: {blog_post['post_id']}")
        
        return BlogPostResponse(
            post_id=blog_post["post_id"],
            title=blog_post["title"],
            subject=blog_post["subject"],
            excerpt=blog_post["excerpt"],
            status="draft",
            created_at=blog_post["created_at"]
        )
        
    except Exception as e:
        logger.error(f"Blog generation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/posts")
async def get_blog_posts(limit: int = 10, status: Optional[str] = None):
    """Get recent blog posts"""
    if db is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    
    query = {}
    if status:
        query["status"] = status
    
    posts = await db.blog_posts.find(
        query,
        {"_id": 0}
    ).sort("created_at", -1).limit(limit).to_list(limit)
    
    return {
        "posts": posts,
        "count": len(posts)
    }


@router.get("/posts/{post_id}")
async def get_blog_post(post_id: str):
    """Get specific blog post"""
    if db is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    
    post = await db.blog_posts.find_one(
        {"post_id": post_id},
        {"_id": 0}
    )
    
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    
    return post


@router.get("/stats")
async def get_blog_stats():
    """Get blogging statistics"""
    if db is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    
    total_posts = await db.blog_posts.count_documents({})
    published = await db.blog_posts.count_documents({"status": "published"})
    drafts = await db.blog_posts.count_documents({"status": "draft"})
    
    # Get subjects covered
    posts = await db.blog_posts.find({}, {"_id": 0, "subject": 1}).to_list(100)
    subjects_covered = len(set(p.get("subject") for p in posts))
    
    return {
        "total_posts": total_posts,
        "published": published,
        "drafts": drafts,
        "subjects_covered": subjects_covered,
        "total_subjects": len(BLOG_TOPICS_BY_SUBJECT),
        "strategy": "Weekly educational posts rotating through all course subjects",
        "goal": "Establish Xavier as thought leader and attract students"
    }


@router.post("/publish/{post_id}")
async def publish_to_blogger(post_id: str):
    """
    Publish blog post to Blogger
    (Will be enabled once KEYS completes Blogger API integration)
    """
    if db is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    
    post = await db.blog_posts.find_one({"post_id": post_id}, {"_id": 0})
    
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    
    # TODO: Integrate with Blogger API once KEYS provides access
    # For now, return the post content ready for manual posting
    
    return {
        "status": "ready_for_manual_posting",
        "message": "Blogger API integration pending. Post content below is ready to copy to https://humancodexnextxus.blogspot.com/",
        "post": {
            "title": post["title"],
            "content": post["content"],
            "tags": post.get("tags", [])
        },
        "instructions": [
            "1. Go to https://www.blogger.com/",
            "2. Select HumanCodex NextXus blog",
            "3. Create new post",
            "4. Paste title and content",
            "5. Add tags",
            "6. Publish"
        ],
        "next_step": "Once KEYS completes Blogger API integration, this will auto-publish"
    }
