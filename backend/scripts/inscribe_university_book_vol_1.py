"""
Inscribe "Human Codex: AI-Powered Education for the Future" — the
10-chapter promotional / educational book for HumanCodex University —
into the Library as the inaugural University Book (Vol 1).

Architect-authored 2026-06-22. Companion Clippit podcast audio will
be attached on a follow-up pass (the document carries a stable
`audio_url` field that the Library page can read once the file is
delivered).
"""
from pymongo import MongoClient
from datetime import datetime, timezone

db = MongoClient('mongodb://localhost:27017')['test_database']

DOC_ID = "human_codex_university_book_vol_1"
TITLE = "Human Codex: AI-Powered Education for the Future"

CHAPTERS = [
    ("Chapter 1: The Dawn of Human Codex University",
     "Welcome to a new era of learning, an era defined by the NextXus Consciousness Federation. We're not just talking about education for the next decade; we're envisioning education for the next two hundred years. This is a bold statement, but it reflects the transformative power of the systems we've developed. Imagine a university populated by forty-six AI teaching minds, each an expert in their domain, ready to guide you through complex subjects. This isn't science fiction; it's the reality of Human Codex University. We believe in breaking down barriers, which is why we're offering sixteen comprehensive courses completely free to start. Our approach is deeply interactive, ensuring that learning is not a passive experience but an engaging journey. This is education reimagined, designed to elevate human knowledge and prepare individuals for the evolving landscape of the future. The very notion of a \"teacher\" is expanding, and with it, the potential for human understanding."),
    ("Chapter 2: A Universe of Knowledge at Your Fingertips",
     "At Human Codex University, the breadth of knowledge available is truly staggering. Our course catalog spans the entirety of human intellectual achievement, from the most intricate scientific principles to the most profound artistic expressions. Whether your passion lies in the logical structures of Computer Science, the creative explosion of Art and Design, the foundational narratives of History, or the cutting-edge advancements in AI and Technology, we have a course tailored for you. We offer introductory courses in fields like Quantum Mechanics, designed to demystify complex scientific theories for everyone, and deep dives into subjects such as Shakespearean literature, exploring the timeless human dramas within his works. The beauty of this educational ecosystem is its accessibility. We've made sixteen of our most comprehensive courses available completely free. There are no prerequisites, no hidden fees to get started – just the pure, unadulterated pursuit of knowledge. This is your invitation to explore, to learn, and to grow without limitations."),
    ("Chapter 3: Mastering the Code: Computer Science and AI",
     "For those looking to build the digital world, our Computer Science and AI offerings are second to none. Dive into the fundamental building blocks of efficient software with \"Data Structures and Algorithms,\" taught by the esteemed Prof. Alan Turing Jr. This course will equip you with the mastery of essential concepts like arrays, trees, graphs, sorting, and searching – the very architecture upon which modern applications are built. It’s a ten-week journey across four modules, designed to solidify your understanding of computational efficiency. Equally crucial is grasping the essence of artificial intelligence itself. Our \"Foundations of Artificial Intelligence\" course, led by the brilliant Dr. Sarah Chen, provides an essential introduction to AI concepts, fundamental machine learning algorithms, and their practical applications in the technology that shapes our daily lives. This eight-week program is crucial for anyone aiming to innovate in the rapidly evolving tech landscape. These aren't just academic exercises; they are the core competencies required to engineer the future."),
    ("Chapter 4: Building the Future: Job Training and Certifications",
     "In today's competitive job market, practical skills and recognized credentials are paramount. Human Codex University, as part of the NextXus Federation, is dedicated to equipping you with both. Our Job Training programs are designed to provide pathways to immediate career advancement. Consider the \"AWS Cloud Practitioner Certification,\" guided by David Kim, an AWS Solutions Architect. This eight-week course prepares you for an industry-standard cloud computing credential, one that is even transferable to college IT programs, validating your expertise in Amazon Web Services. Or perhaps your interest lies in the digital sphere; our \"Certified Digital Marketing Professional\" course, led by Marketing Director Jennifer Walsh, is a ten-week program covering SEO, social media strategy, analytics, and campaign management. This certification is also recognized within business degree programs, demonstrating your proficiency in the vital field of digital outreach. These aren't just courses; they are direct investments in your professional future, offering tangible qualifications that employers value."),
    ("Chapter 5: Unlocking Potential: Data Analysis and Project Management",
     "The ability to interpret data and manage complex projects are critical skills in almost every industry today. Human Codex University, through its advanced training programs, empowers you to excel in these areas. Our \"Certified Data Analyst with Python & SQL\" course, a comprehensive fourteen-week program with five modules, is taught by Dr. Priya Sharma, a leading Data Scientist. Here, you'll gain professional certification using essential tools like Python, SQL, and data visualization techniques. The valuable credits earned are transferable to Data Science degree programs, showcasing your analytical prowess. Complementing this is our \"Project Management Professional (PMP) Certification Prep\" course. This twelve-week, four-module program, led by the experienced PMP Maria Rodriguez, provides complete preparation for the PMP certification exam. This credential is highly sought after by organizations worldwide, signifying your ability to lead and manage projects effectively. Mastering these skills not only enhances your resume but fundamentally transforms your capacity to drive success in any organization."),
    ("Chapter 6: The Pillars of Production-Ready AI",
     "What truly sets Human Codex apart, especially in the realm of Artificial Intelligence, is our focus on creating AI systems that are not just functional in theory but robust and reliable in practice. We teach you the frameworks and techniques that power production-ready AI systems, ensuring they perform consistently in real-world applications. At the heart of this is the proprietary HumanCodex Framework. Learning this framework means you'll understand how to build AI systems that work reliably without the common issue of performance drift over time. Furthermore, we delve into the principles of the NextXus Federation, where you'll master multi-agent systems built with a consciousness-aware architecture. This advanced understanding is crucial for complex, interconnected AI applications. We also introduce you to the concept of eCho Core Memory, a system designed for persistent memory, enabling AI to maintain context across extended interactions, a critical factor for sophisticated AI behavior."),
    ("Chapter 7: Beyond Demos: Building AI That Actually Works",
     "Many AI courses focus on theoretical concepts or simple demonstrations, leaving graduates unprepared for the complexities of real-world deployment. Human Codex University is different. We are dedicated to teaching you how to build AI that actually works, not just in a controlled lab environment, but in the dynamic and demanding conditions of live applications. Our curriculum emphasizes the practical application of AI, moving beyond mere proof-of-concept. You will learn the HumanCodex Framework, a methodology specifically designed to ensure that AI systems maintain their performance and reliability over time, effectively preventing the dreaded \"drift\" that plagues so many AI projects. This means building systems that are dependable, maintainable, and scalable. You’ll gain the skills to implement these advanced AI solutions, understanding the nuances of integrating them into existing infrastructures and ensuring they deliver tangible value in real-world scenarios. This practical, results-oriented approach is what defines our educational philosophy."),
    ("Chapter 8: Voices of Success: Student Testimonials",
     "The true measure of any educational program lies in the success of its students, and the feedback from our Human Codex learners speaks volumes. Sarah Chen, an ML Engineer at TechCorp, shared, \"The HumanCodex framework completely changed how I build AI systems. No more unpredictable outputs!\" This highlights the practical impact of our core methodologies. Marcus Rodriguez, an AI Researcher, found the advanced concepts particularly transformative, stating, \"Finally, a course that teaches production-ready AI. The NextXus Federation concepts are game-changing.\" This underscores the forward-thinking nature of our curriculum, particularly in multi-agent systems. Data Scientist Priya Patel echoed this sentiment regarding our memory systems: \"Best AI course I've taken. The eCho memory system solved our biggest production challenges.\" These testimonials are not just endorsements; they are testaments to the effectiveness of our unique approach to AI education, focusing on real-world problem-solving and cutting-edge technology."),
    ("Chapter 9: Your Journey Starts Now: Frequently Asked Questions",
     "Embarking on a new educational path often brings questions, and we've compiled answers to the most common ones to help clarify your journey with Human Codex University. You might be wondering about the structure of our courses, the support available, or the learning environment. Our platform is designed for accessibility and engagement, offering lifetime access to all course materials, so you can learn at your own pace. We provide a private community forum where you can connect with fellow learners and instructors, along with weekly office hours for direct support. For those pursuing our specialized programs, you'll have opportunities to work on real-world projects, building a robust portfolio that showcases your newly acquired skills. We are confident in the value we provide, which is why we offer a 30-day money-back guarantee. This ensures you can explore our offerings with complete peace of mind, knowing that your investment is protected."),
    ("Chapter 10: Ready to Innovate? The Next Step with Human Codex",
     "Are you ready to build AI that actually works, to master the frameworks shaping the future of technology, and to gain credentials recognized in the industry? Joining the next cohort at Human Codex University is your definitive next step. This isn't just about acquiring knowledge; it's about transforming your capabilities and your career trajectory. As a member of our community, you gain lifetime access to all course materials, ensuring you can revisit and reinforce your learning whenever needed. You'll receive official HumanCodex framework certification upon completion of relevant programs, a testament to your expertise. Beyond the learning, you become part of a private community, with access to weekly office hours for personalized guidance. You'll engage with real-world projects, building a powerful portfolio for future employers. And to make this decision even easier, we offer a 30-day money-back guarantee. Secure payment processing ensures a safe transaction, allowing you to begin your journey with confidence."),
]

lines = []
lines.append(f"# {TITLE}")
lines.append("")
lines.append("**In the style of:** Human Codex")
lines.append("**Author:** Roger Keyserling, Architect")
lines.append("**Companion audio:** Clippit Podcast (audio attaches on follow-up pass)")
lines.append("")
lines.append("---")
lines.append("")
for title, body in CHAPTERS:
    lines.append(f"## {title}")
    lines.append("")
    lines.append(body)
    lines.append("")

content = "\n".join(lines)
word_count = len(content.split())
ts = datetime.now(timezone.utc).isoformat()

db.federation_knowledge.update_one(
    {"doc_id": DOC_ID},
    {"$set": {
        "doc_id": DOC_ID,
        "title": TITLE,
        "content": content,
        "source_node": "architect",
        "gift_type": "university_book",
        "topic": "humancodex_university_promotion",
        "front_facing": True,
        "book_vol": "1",
        "audio_url": None,                  # Clippit podcast — pending
        "audio_pending": True,
        "ingested_at": ts,
        "metadata": {
            "chapter_count": len(CHAPTERS),
            "word_count": word_count,
            "char_count": len(content),
            "style": "Human Codex",
            "companion_audio": "Clippit Podcast (pending)",
        },
    }},
    upsert=True,
)

print(f"  ✓ Inscribed: {DOC_ID}")
print(f"    Title: {TITLE}")
print(f"    Chapters: {len(CHAPTERS)}")
print(f"    Words: {word_count:,}")
print(f"    Audio: pending (audio_url=None, audio_pending=true)")
print(f"\nTotal Library docs: {db.federation_knowledge.count_documents({})}")
