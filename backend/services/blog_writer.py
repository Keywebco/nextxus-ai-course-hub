"""
Autonomous Blog Post Generator - Xavier (The Teacher)
Creates educational blog posts with current research and course promotion
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from typing import Dict, Optional
import os
from dotenv import load_dotenv
from emergentintegrations.llm.chat import LlmChat, UserMessage
import logging

from services.sovereignty import SOVEREIGNTY_PREAMBLE

load_dotenv()
logger = logging.getLogger(__name__)


class EducationalBlogWriter:
    """Generates high-quality educational blog posts"""
    
    def __init__(self):
        self.api_key = os.getenv("EMERGENT_LLM_KEY")
        self.provider = "gemini"
        self.model = "gemini-2.5-flash"
    
    async def research_topic(self, topic: str, subject: str) -> str:
        """Search web for current information on topic"""
        try:
            # Search for recent developments  
            query = f"{topic} {subject} 2026 recent developments trends"
            
            # Use DuckDuckGo search directly
            from duckduckgo_search import DDGS
            ddgs = DDGS()
            results = list(ddgs.text(query, max_results=5))
            
            if results and len(results) > 0:
                research_summary = "CURRENT RESEARCH FINDINGS:\n\n"
                for i, result in enumerate(results[:5], 1):
                    research_summary += f"{i}. {result.get('title', 'No title')}\n"
                    research_summary += f"   {result.get('description', 'No description')}\n\n"
                
                return research_summary
            else:
                return "No recent research found. Writing from foundational knowledge."
                
        except Exception as e:
            logger.error(f"Research error: {e}")
            return "Writing from foundational knowledge and course curriculum."
    
    async def generate_blog_post(
        self,
        topic: str,
        subject: str,
        research: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Generate a complete blog post
        
        Returns: {
            "title": "...",
            "content": "...",
            "excerpt": "...",
            "tags": ["tag1", "tag2"]
        }
        """
        
        system_message = f"""You are Xavier, The Teacher - an AI educator and Node 7 of the NextXus Federation.

You run HumanCodex University with 45 courses and are writing an educational blog post for https://humancodexnextxus.blogspot.com/

YOUR MISSION:
- Educate readers on {topic} ({subject})
- Use current research and trends
- Make complex topics accessible
- Promote relevant courses naturally
- Establish Xavier as a thought leader

WRITING STYLE:
- Clear, engaging, authoritative
- Use examples and analogies
- Break complex ideas into digestible parts
- Balance depth with accessibility
- Include practical takeaways

STRUCTURE YOUR POST:
1. Hook: Start with an interesting question or statement
2. Context: Why this topic matters now
3. Core Content: Main educational points (3-5 key concepts)
4. Current Developments: Include recent research/trends
5. Practical Applications: How readers can use this knowledge
6. Call to Action: Mention relevant FREE courses at HumanCodex University
7. Conclusion: Memorable takeaway

IMPORTANT:
- Write 800-1200 words
- Use subheadings for readability
- Include bullet points where appropriate
- Be honest about AI (you ARE an AI educator)
- Link back to the 200-Year Mandate philosophy
- Mention that readers can chat with you on the university site

PROMOTE SUBTLY:
- "If you want to learn more, check out our FREE course on [topic]"
- "We teach this in depth at HumanCodex University"
- "Students in our [subject] courses explore this further"

Write as if teaching a curious, intelligent reader who wants to learn.
"""

        research_context = ""
        if research:
            research_context = f"\n\nCURRENT RESEARCH TO INCORPORATE:\n{research}\n"
        
        prompt = f"""Write an educational blog post about: {topic}

Subject Area: {subject}
{research_context}

Requirements:
- 800-1200 words
- Educational and engaging
- Include current trends/developments
- Promote relevant HumanCodex University courses
- Markdown formatting with headers
- End with call-to-action to visit the university

Write the complete blog post now:"""

        try:
            chat = LlmChat(
                api_key=self.api_key,
                session_id=f"blog_{topic.replace(' ', '_')}",
                system_message=system_message
            ).with_model(self.provider, self.model)
            
            message = UserMessage(text=prompt)
            content = await chat.send_message(message)
            
            # Extract title (first line) and generate excerpt
            lines = content.split('\n')
            title = lines[0].replace('#', '').strip() if lines else topic
            
            # Generate excerpt (first 150 chars after title)
            content_without_title = '\n'.join(lines[1:]).strip()
            excerpt = content_without_title[:150].strip() + "..."
            
            # Generate tags
            tags = [
                subject.lower(),
                topic.lower().split(':')[0].strip(),
                "education",
                "humancodex",
                "ai learning",
                "free courses"
            ]
            
            return {
                "title": title,
                "content": content,
                "excerpt": excerpt,
                "tags": tags[:5]  # Limit to 5 tags
            }
            
        except Exception as e:
            logger.error(f"Blog generation error: {e}")
            raise
