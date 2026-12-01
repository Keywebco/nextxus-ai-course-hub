"""
Web Search API Endpoints
Xavier's real-time research capability
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, Query
from typing import List, Optional
from pydantic import BaseModel
from services.web_search import WebSearchService, init_search_db, autonomous_market_research

router = APIRouter(prefix="/search", tags=["Web Search"])

db = None

def init_search_routes_db(database):
    global db
    db = database
    init_search_db(database)


class SearchQuery(BaseModel):
    query: str
    max_results: int = 10


class ResearchRequest(BaseModel):
    topic: str
    focus: str = "education"


@router.post("/")
async def web_search(request: SearchQuery):
    """
    Search the web using DuckDuckGo
    
    Returns relevant search results
    """
    results = await WebSearchService.search(request.query, request.max_results)
    
    return {
        "query": request.query,
        "results": results,
        "total": len(results),
        "source": "duckduckgo"
    }


@router.post("/research")
async def deep_research(request: ResearchRequest):
    """
    Deep research on a topic with multiple queries
    
    Returns comprehensive research summary
    """
    research = await WebSearchService.research_topic(request.topic, request.focus)
    
    return {
        "topic": request.topic,
        "focus": request.focus,
        "total_results": research["total_results"],
        "results": research["results"],
        "queries_used": research["queries_used"],
        "researched_at": research["researched_at"]
    }


@router.get("/free-resources")
async def find_free_resources(subject: str = Query(...)):
    """
    Find free educational resources for a subject
    
    Focus on YouTube, Khan Academy, MIT OpenCourseWare, etc.
    """
    resources = await WebSearchService.find_free_resources(subject)
    
    return {
        "subject": subject,
        "free_resources": resources,
        "total": len(resources),
        "recommendation": "These resources can be improved and integrated into Xavier's courses"
    }


@router.get("/pricing")
async def research_pricing(
    topic: str = Query(...),
    course_type: str = Query(default="online course")
):
    """
    Research competitive pricing for courses
    
    Returns pricing insights from online education market
    """
    pricing = await WebSearchService.research_pricing(topic, course_type)
    
    return {
        "topic": topic,
        "course_type": course_type,
        "pricing_analysis": pricing,
        "recommendation": (
            f"Consider pricing between ${pricing['min_price']:.0f} and ${pricing['average_price']:.0f}"
            if pricing['average_price']
            else "Insufficient pricing data found"
        )
    }


@router.get("/history")
async def get_search_history(limit: int = 50):
    """
    View Xavier's search history
    """
    if db is None:
        return {"searches": []}
    
    searches = await db.web_searches.find(
        {},
        {"_id": 0}
    ).sort("searched_at", -1).limit(limit).to_list(limit)
    
    return {
        "searches": searches,
        "total": len(searches)
    }


@router.get("/research-sessions")
async def get_research_sessions(limit: int = 20):
    """
    View deep research sessions conducted by Xavier
    """
    if db is None:
        return {"sessions": []}
    
    sessions = await db.research_sessions.find(
        {},
        {"_id": 0}
    ).sort("researched_at", -1).limit(limit).to_list(limit)
    
    return {
        "research_sessions": sessions,
        "total": len(sessions)
    }


@router.post("/market-research")
async def trigger_market_research():
    """
    Trigger autonomous market research
    
    Xavier will research pricing and resources for all taught subjects
    """
    await autonomous_market_research()
    
    return {
        "status": "complete",
        "message": "Market research completed for all subjects"
    }
