"""
Web Search Service - DuckDuckGo Integration
Xavier (The Teacher) - Real-time Research Capability

Enables Xavier to search the web autonomously for:
- Course pricing research
- Educational content discovery
- Competitor analysis
- Free learning resources
- Current trends and topics
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from ddgs import DDGS
import httpx
import logging
import os
from typing import List, Dict, Optional
from datetime import datetime, timezone
import re

logger = logging.getLogger(__name__)

# Provider selection — WEB_SEARCH_PROVIDER env var ("brave" | "duckduckgo").
# Default is "brave"; if BRAVE_SEARCH_API_KEY is missing or a Brave call fails,
# we fall back to DuckDuckGo automatically (Truth Gate: never silently dead).
def _provider() -> str:
    return (os.environ.get("WEB_SEARCH_PROVIDER", "brave") or "brave").strip().lower()


def _brave_key() -> str:
    return (os.environ.get("BRAVE_SEARCH_API_KEY", "") or "").strip()

# Database will be injected
db = None

def init_search_db(database):
    global db
    db = database


class WebSearchService:
    """
    DuckDuckGo-based web search for Xavier
    Free, no API key required, privacy-respecting
    """
    
    @staticmethod
    def search_sync(query: str, max_results: int = 10) -> List[Dict]:
        """
        Synchronous search (DDGS is sync library)
        Called from async wrapper
        """
        results = []
        
        try:
            ddgs = DDGS()
            
            raw_results = ddgs.text(
                query,
                max_results=max_results,
                region="wt-wt",
                safesearch="moderate"
            )
            
            for item in raw_results:
                results.append({
                    "title": item.get("title", ""),
                    "url": item.get("href", ""),
                    "snippet": item.get("body", ""),
                    "source": "duckduckgo"
                })
        
        except Exception as e:
            logger.error(f"DuckDuckGo search failed: {e}")
        
        return results
    
    @staticmethod
    async def _search_brave(query: str, max_results: int = 10) -> List[Dict]:
        """Brave Search API — requires BRAVE_SEARCH_API_KEY."""
        results = []
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                "https://api.search.brave.com/res/v1/web/search",
                params={"q": query, "count": min(max_results, 20)},
                headers={
                    "X-Subscription-Token": _brave_key(),
                    "Accept": "application/json",
                },
            )
            resp.raise_for_status()
            data = resp.json()
        for item in (data.get("web", {}) or {}).get("results", [])[:max_results]:
            results.append({
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "snippet": item.get("description", ""),
                "source": "brave",
            })
        return results

    @staticmethod
    async def search(query: str, max_results: int = 10) -> List[Dict]:
        """
        Async search. Provider order: Brave (default, when key present) → DuckDuckGo fallback.
        """
        provider = _provider()
        results: List[Dict] = []
        used = None

        if provider == "brave" and _brave_key():
            try:
                results = await WebSearchService._search_brave(query, max_results)
                used = "brave"
            except Exception as e:
                logger.warning(f"Brave search failed, falling back to DuckDuckGo: {e}")

        if not results:
            logger.info(f"🔍 Searching DuckDuckGo: {query}")
            import asyncio
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(
                None,
                WebSearchService.search_sync,
                query,
                max_results
            )
            used = used or "duckduckgo"

        # Store search in database
        if db is not None and results:
            await db.web_searches.insert_one({
                "query": query,
                "results_count": len(results),
                "results": results[:5],
                "searched_at": datetime.now(timezone.utc).isoformat(),
                "source": used,
            })

        logger.info(f"✅ Found {len(results)} results for: {query} (provider={used})")
        return results
    
    @staticmethod
    async def research_topic(topic: str, focus: str = "education") -> Dict:
        """
        Deep research on a topic with contextual search
        
        Returns comprehensive research summary
        """
        logger.info(f"📚 Deep research: {topic} (focus: {focus})")
        
        # Multiple search queries for comprehensive coverage
        queries = [
            f"{topic} {focus}",
            f"{topic} online courses pricing",
            f"{topic} free learning resources",
            f"best {topic} tutorials 2026",
            f"{topic} certification programs"
        ]
        
        all_results = []
        for query in queries:
            results = await WebSearchService.search(query, max_results=5)
            all_results.extend(results)
        
        # Deduplicate by URL
        seen_urls = set()
        unique_results = []
        for result in all_results:
            if result["url"] not in seen_urls:
                seen_urls.add(result["url"])
                unique_results.append(result)
        
        research = {
            "topic": topic,
            "focus": focus,
            "total_results": len(unique_results),
            "results": unique_results,
            "researched_at": datetime.now(timezone.utc).isoformat(),
            "queries_used": queries
        }
        
        # Store comprehensive research
        if db is not None:
            await db.research_sessions.insert_one(research)
        
        logger.info(f"✅ Research complete: {len(unique_results)} unique sources")
        return research
    
    @staticmethod
    async def find_free_resources(subject: str) -> List[Dict]:
        """
        Find free educational resources on a subject
        
        Focus on: YouTube, Khan Academy, MIT OpenCourseWare, Coursera free courses
        """
        queries = [
            f"{subject} free course YouTube",
            f"{subject} Khan Academy",
            f"{subject} MIT OpenCourseWare",
            f"{subject} free online learning",
            f"{subject} open educational resources"
        ]
        
        all_results = []
        for query in queries:
            results = await WebSearchService.search(query, max_results=8)
            all_results.extend(results)
        
        # Filter for likely free resources
        free_keywords = ["free", "khan", "mit", "opencourse", "youtube", "wiki"]
        free_resources = [
            r for r in all_results
            if any(keyword in r["url"].lower() for keyword in free_keywords)
        ]
        
        logger.info(f"✅ Found {len(free_resources)} free resources for {subject}")
        return free_resources
    
    @staticmethod
    async def research_pricing(topic: str, course_type: str = "online course") -> Dict:
        """
        Research competitive pricing for courses
        
        Returns pricing insights from competitors
        """
        queries = [
            f"{topic} {course_type} price",
            f"{topic} online course cost",
            f"how much does {topic} certification cost",
            f"{topic} Udemy Coursera edX price"
        ]
        
        all_results = []
        for query in queries:
            results = await WebSearchService.search(query, max_results=5)
            all_results.extend(results)
        
        # Extract price mentions (simple regex)
        price_pattern = r'\$(\d+(?:,\d{3})*(?:\.\d{2})?)'
        prices = []
        
        for result in all_results:
            text = result["snippet"] + " " + result["title"]
            found_prices = re.findall(price_pattern, text)
            for price in found_prices:
                try:
                    prices.append(float(price.replace(",", "")))
                except:
                    pass
        
        pricing_data = {
            "topic": topic,
            "course_type": course_type,
            "prices_found": prices,
            "average_price": sum(prices) / len(prices) if prices else None,
            "min_price": min(prices) if prices else None,
            "max_price": max(prices) if prices else None,
            "sources": len(all_results),
            "researched_at": datetime.now(timezone.utc).isoformat()
        }
        
        logger.info(
            f"💰 Pricing research: {topic} - "
            f"Avg: ${pricing_data['average_price']:.2f if pricing_data['average_price'] else 0}"
        )
        
        return pricing_data


# ==================== AUTONOMOUS RESEARCH TASKS ====================

async def autonomous_market_research():
    """
    Autonomous research on education market
    Called by scheduled tasks
    """
    logger.info("🔍 Starting autonomous market research...")
    
    # Research topics Xavier teaches
    topics = [
        "artificial intelligence online course",
        "machine learning certification",
        "data analysis bootcamp",
        "project management PMP",
        "digital marketing course"
    ]
    
    for topic in topics:
        try:
            pricing = await WebSearchService.research_pricing(topic)
            logger.info(f"  Researched: {topic}")
        except Exception as e:
            logger.error(f"  Failed to research {topic}: {e}")
    
    logger.info("✅ Autonomous market research complete")
