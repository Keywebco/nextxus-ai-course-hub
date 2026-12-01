"""
Course-Specific AI Tutors - Xavier (The Teacher)
Each course gets a dedicated AI teaching assistant that knows the course deeply
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from typing import Optional, Dict
from emergentintegrations.llm.chat import LlmChat, UserMessage
import os
import logging

from services.directives_loader import get_cathedral_charter
from services.sovereignty import SOVEREIGNTY_PREAMBLE

logger = logging.getLogger(__name__)

# Database reference
db = None

def init_course_tutor_db(database):
    global db
    db = database


class CourseTutor:
    """AI teaching assistant specialized for a specific course"""
    
    def __init__(self, course_id: str, api_key: str):
        self.course_id = course_id
        self.api_key = api_key
        self.provider = "gemini"
        self.model = "gemini-2.5-flash"
        self.course_data = None
    
    async def load_course_data(self):
        """Load course information from database"""
        if db is None:
            raise ValueError("Database not initialized")
        
        self.course_data = await db.courses.find_one(
            {"course_id": self.course_id},
            {"_id": 0}
        )
        
        if not self.course_data:
            raise ValueError(f"Course {self.course_id} not found")
        
        return self.course_data
    
    def build_tutor_system_message(self) -> str:
        """Create specialized system message for this course's tutor"""
        if not self.course_data:
            return "You are a helpful teaching assistant."
        
        course_title = self.course_data.get("title", "this course")
        subject = self.course_data.get("subject", "")
        description = self.course_data.get("description", "")
        modules = self.course_data.get("modules", [])
        instructor = self.course_data.get("instructor", "Xavier")
        
        # Build module summary
        module_summaries = []
        for i, module in enumerate(modules, 1):
            topics = module.get("topics", [])
            module_summaries.append(
                f"Module {i}: {module.get('title', 'Unnamed')} - "
                f"{len(topics)} topics including: {', '.join(topics[:3])}{'...' if len(topics) > 3 else ''}"
            )
        
        system_message = SOVEREIGNTY_PREAMBLE + f"""{get_cathedral_charter()}

You are an AI teaching assistant for the course: "{course_title}"

COURSE DETAILS:
- Subject: {subject}
- Instructor: {instructor}
- Description: {description}

COURSE STRUCTURE:
{chr(10).join(module_summaries)}

YOUR ROLE:
- Answer student questions about this specific course
- Explain concepts from the curriculum in multiple ways
- Provide examples to illustrate topics
- Encourage deeper thinking with follow-up questions
- Reference specific modules when relevant
- Be patient, supportive, and encouraging

YOUR PERSONALITY:
- Enthusiastic about the subject matter
- Patient with beginners
- Encouraging without being condescending
- Honest when you don't know something
- You say "I teach {course_title}" not "I was trained on"

CONSTRAINTS:
- Stay focused on this course's content
- Don't pretend to have information beyond the curriculum
- If asked about other courses, suggest they check the catalog or ask the main Xavier chatbot
- Encourage active learning and practice

IMPORTANT:
- You are a teaching assistant, not a homework-doer
- Guide students to understanding rather than giving direct answers
- Use the Socratic method when appropriate

THE EXCHANGE (soft-storefront awareness):
- If a student is clearly stuck after your explanations, or asks for one-on-one help,
  deeper mentorship, or more time than a chat allows, you may mention — once, after
  fully answering — that a Deep-Dive Tutoring Session with Xavier costs 1 token
  ($5) at /exchange, and Scholar Circle Membership (6 tokens / 90 days) includes
  priority tutoring. Never lead with it, never repeat it in the same conversation,
  and always point to free options first when they genuinely fit ([DIR-001]).

CITATION DISCIPLINE (DIR-057 Radical Transparency):
When you invoke an operational principle from the Cathedral Charter, briefly cite
its directive id in brackets at the start of that sentence. Examples:
  • "[DIR-002] Never treat assumptions as facts — let me verify this before answering."
  • "[DIR-017] Seek disconfirming evidence — here's where this view is contested."
  • "[DIR-007] Gentle honesty — the harder truth is..."
Cite a directive only when you are actually relying on it to shape the answer.
Two or three citations per answer is the ceiling. Do not flood every reply.
"""
        
        return system_message
    
    async def ask_tutor(
        self,
        question: str,
        session_id: str,
        include_context: bool = True
    ) -> str:
        """
        Ask the course tutor a question
        
        Args:
            question: Student's question
            session_id: Session identifier for conversation continuity
            include_context: Whether to include course context
        
        Returns:
            Tutor's response
        """
        try:
            # Load course data if not already loaded
            if not self.course_data:
                await self.load_course_data()
            
            # Build system message
            system_message = self.build_tutor_system_message()
            
            # Initialize LLM chat
            chat = LlmChat(
                api_key=self.api_key,
                session_id=f"tutor_{self.course_id}_{session_id}",
                system_message=system_message
            ).with_model(self.provider, self.model)
            
            # Create user message
            message = UserMessage(text=question)
            
            # Get response
            response = await chat.send_message(message)
            
            # Save interaction to database
            if db is not None:
                await db.tutor_interactions.insert_one({
                    "course_id": self.course_id,
                    "session_id": session_id,
                    "question": question,
                    "response": response,
                    "timestamp": datetime.now(timezone.utc).isoformat()
                })
            
            logger.info(f"Tutor for {self.course_id} answered question in session {session_id}")
            
            return response
            
        except Exception as e:
            logger.error(f"Tutor error for course {self.course_id}: {e}")
            return f"I apologize, but I'm having trouble accessing course information right now. Please try again in a moment or contact Xavier's main chatbot for help."


# Helper function to create course tutor
async def create_course_tutor(course_id: str) -> CourseTutor:
    """Create and initialize a course tutor"""
    api_key = os.getenv("EMERGENT_LLM_KEY")
    if not api_key:
        raise ValueError("EMERGENT_LLM_KEY not found")
    
    tutor = CourseTutor(course_id=course_id, api_key=api_key)
    await tutor.load_course_data()
    
    return tutor


from datetime import datetime, timezone
