"""
Seed Database with Initial Courses
Xavier - The Teacher
Multi-Subject University Platform
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
import asyncio
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']


COURSES = [
    # AI & Machine Learning
    {
        "course_id": "ai_ml_001",
        "title": "Foundations of Artificial Intelligence",
        "subject": "AI & Machine Learning",
        "level": "Beginner",
        "description": "Introduction to AI concepts, machine learning algorithms, and practical applications in modern technology.",
        "instructor": "Dr. Sarah Chen",
        "duration": "8 weeks",
        "price": 199.00,
        "modules": [
            {
                "module_id": "ai_001_m1",
                "title": "Introduction to AI",
                "description": "What is AI? History and evolution of artificial intelligence",
                "duration": "1 week",
                "topics": ["AI History", "Types of AI", "Current Applications"]
            },
            {
                "module_id": "ai_001_m2",
                "title": "Machine Learning Basics",
                "description": "Supervised vs unsupervised learning, algorithms overview",
                "duration": "2 weeks",
                "topics": ["Regression", "Classification", "Clustering", "Neural Networks"]
            },
            {
                "module_id": "ai_001_m3",
                "title": "Deep Learning Fundamentals",
                "description": "Introduction to neural networks and deep learning",
                "duration": "2 weeks",
                "topics": ["Neural Network Architecture", "Backpropagation", "CNNs", "RNNs"]
            },
            {
                "module_id": "ai_001_m4",
                "title": "AI Ethics & Future",
                "description": "Ethical considerations and future of AI",
                "duration": "1 week",
                "topics": ["Bias in AI", "Privacy", "AI Safety", "Future Trends"]
            }
        ],
        "prerequisites": ["Basic programming knowledge", "High school mathematics"],
        "learning_outcomes": [
            "Understand core AI and ML concepts",
            "Build basic machine learning models",
            "Evaluate ethical implications of AI",
            "Apply AI solutions to real-world problems"
        ],
        "status": "active"
    },
    
    # Art & Design
    {
        "course_id": "art_001",
        "title": "Renaissance Art: Masters and Movements",
        "subject": "Art & Design",
        "level": "Intermediate",
        "description": "Explore the artistic revolution of the Renaissance period, from Michelangelo to Da Vinci.",
        "instructor": "Prof. Isabella Romano",
        "duration": "6 weeks",
        "price": 149.00,
        "modules": [
            {
                "module_id": "art_001_m1",
                "title": "Birth of Renaissance",
                "description": "Historical context and early Renaissance in Florence",
                "duration": "1 week",
                "topics": ["14th Century Italy", "Giotto", "Brunelleschi", "Perspective"]
            },
            {
                "module_id": "art_001_m2",
                "title": "The Great Masters",
                "description": "Leonardo, Michelangelo, and Raphael",
                "duration": "2 weeks",
                "topics": ["Da Vinci's Techniques", "Sistine Chapel", "School of Athens"]
            },
            {
                "module_id": "art_001_m3",
                "title": "Northern Renaissance",
                "description": "Art beyond Italy: Van Eyck, Dürer, Bosch",
                "duration": "2 weeks",
                "topics": ["Flemish Art", "German Renaissance", "Oil Painting Techniques"]
            }
        ],
        "prerequisites": ["Basic art history knowledge"],
        "learning_outcomes": [
            "Identify major Renaissance artworks and artists",
            "Understand Renaissance techniques and innovations",
            "Analyze social and cultural context of Renaissance art"
        ],
        "status": "active"
    },
    
    # Science
    {
        "course_id": "sci_001",
        "title": "Quantum Mechanics for Everyone",
        "subject": "Science",
        "level": "Beginner",
        "description": "Demystifying quantum physics: understand the strange world of particles, waves, and probability.",
        "instructor": "Dr. James Mitchell",
        "duration": "10 weeks",
        "price": 179.00,
        "modules": [
            {
                "module_id": "sci_001_m1",
                "title": "Classical vs Quantum",
                "description": "Breaking down classical physics assumptions",
                "duration": "1 week",
                "topics": ["Newtonian Physics", "Maxwell's Equations", "Limits of Classical"]
            },
            {
                "module_id": "sci_001_m2",
                "title": "Wave-Particle Duality",
                "description": "Light and matter behaving as both waves and particles",
                "duration": "2 weeks",
                "topics": ["Double-slit Experiment", "Photoelectric Effect", "De Broglie Waves"]
            },
            {
                "module_id": "sci_001_m3",
                "title": "Uncertainty Principle",
                "description": "Heisenberg's principle and quantum measurement",
                "duration": "2 weeks",
                "topics": ["Measurement Problem", "Observer Effect", "Quantum States"]
            },
            {
                "module_id": "sci_001_m4",
                "title": "Quantum Applications",
                "description": "Modern technology powered by quantum mechanics",
                "duration": "2 weeks",
                "topics": ["Quantum Computing", "Quantum Cryptography", "Quantum Sensors"]
            }
        ],
        "prerequisites": ["High school physics", "Basic calculus helpful but not required"],
        "learning_outcomes": [
            "Understand fundamental quantum concepts",
            "Explain wave-particle duality and uncertainty",
            "Recognize quantum applications in modern technology"
        ],
        "status": "active"
    },
    
    # History
    {
        "course_id": "hist_001",
        "title": "Ancient Civilizations: Egypt, Greece, and Rome",
        "subject": "History",
        "level": "Beginner",
        "description": "Journey through the ancient world and discover the foundations of modern civilization.",
        "instructor": "Prof. Marcus Antonius",
        "duration": "12 weeks",
        "price": 169.00,
        "modules": [
            {
                "module_id": "hist_001_m1",
                "title": "Ancient Egypt",
                "description": "Pharaohs, pyramids, and the Nile civilization",
                "duration": "3 weeks",
                "topics": ["Old Kingdom", "New Kingdom", "Hieroglyphics", "Daily Life"]
            },
            {
                "module_id": "hist_001_m2",
                "title": "Classical Greece",
                "description": "Democracy, philosophy, and the Golden Age of Athens",
                "duration": "3 weeks",
                "topics": ["Athens vs Sparta", "Persian Wars", "Socrates & Plato", "Alexander"]
            },
            {
                "module_id": "hist_001_m3",
                "title": "Roman Empire",
                "description": "From Republic to Empire: Rome's rise and fall",
                "duration": "4 weeks",
                "topics": ["Roman Republic", "Julius Caesar", "Pax Romana", "Fall of Rome"]
            },
            {
                "module_id": "hist_001_m4",
                "title": "Legacy & Influence",
                "description": "How ancient civilizations shape our world today",
                "duration": "2 weeks",
                "topics": ["Law Systems", "Architecture", "Language", "Philosophy"]
            }
        ],
        "prerequisites": [],
        "learning_outcomes": [
            "Compare and contrast major ancient civilizations",
            "Understand the political and social structures of ancient societies",
            "Trace the influence of ancient cultures on modern civilization"
        ],
        "status": "active"
    },
    
    # Literature
    {
        "course_id": "lit_001",
        "title": "Shakespeare: Tragedies and Comedies",
        "subject": "Literature",
        "level": "Intermediate",
        "description": "Deep dive into Shakespeare's greatest works, analyzing themes, language, and timeless human drama.",
        "instructor": "Dr. Emily Worthington",
        "duration": "8 weeks",
        "price": 139.00,
        "modules": [
            {
                "module_id": "lit_001_m1",
                "title": "Shakespeare's World",
                "description": "Elizabethan England and the Globe Theatre",
                "duration": "1 week",
                "topics": ["Elizabethan Era", "Theatre Culture", "Shakespeare's Life"]
            },
            {
                "module_id": "lit_001_m2",
                "title": "The Great Tragedies",
                "description": "Hamlet, Macbeth, Othello, King Lear",
                "duration": "4 weeks",
                "topics": ["Tragic Heroes", "Fatal Flaws", "Symbolism", "Language Analysis"]
            },
            {
                "module_id": "lit_001_m3",
                "title": "Comedies and Romance",
                "description": "Much Ado, Twelfth Night, The Tempest",
                "duration": "2 weeks",
                "topics": ["Comic Structure", "Mistaken Identity", "Love & Marriage"]
            }
        ],
        "prerequisites": ["High school English"],
        "learning_outcomes": [
            "Analyze Shakespeare's use of language and meter",
            "Understand major themes across Shakespeare's works",
            "Interpret character motivations and dramatic structure"
        ],
        "status": "active"
    },
    
    # Computer Science
    {
        "course_id": "cs_001",
        "title": "Data Structures and Algorithms",
        "subject": "Computer Science",
        "level": "Intermediate",
        "description": "Master the fundamental building blocks of efficient software: arrays, trees, graphs, sorting, and searching.",
        "instructor": "Prof. Alan Turing Jr.",
        "duration": "10 weeks",
        "price": 189.00,
        "modules": [
            {
                "module_id": "cs_001_m1",
                "title": "Arrays and Linked Lists",
                "description": "Linear data structures and their applications",
                "duration": "2 weeks",
                "topics": ["Arrays", "Linked Lists", "Stacks", "Queues"]
            },
            {
                "module_id": "cs_001_m2",
                "title": "Trees and Graphs",
                "description": "Hierarchical and network data structures",
                "duration": "3 weeks",
                "topics": ["Binary Trees", "BST", "AVL Trees", "Graph Theory", "DFS/BFS"]
            },
            {
                "module_id": "cs_001_m3",
                "title": "Sorting and Searching",
                "description": "Efficient algorithms for organizing and finding data",
                "duration": "2 weeks",
                "topics": ["QuickSort", "MergeSort", "Binary Search", "Hashing"]
            },
            {
                "module_id": "cs_001_m4",
                "title": "Algorithm Design",
                "description": "Dynamic programming, greedy algorithms, and complexity",
                "duration": "3 weeks",
                "topics": ["Big O Notation", "DP", "Greedy", "Divide & Conquer"]
            }
        ],
        "prerequisites": ["Programming fundamentals in any language"],
        "learning_outcomes": [
            "Implement common data structures from scratch",
            "Analyze time and space complexity",
            "Choose appropriate algorithms for specific problems"
        ],
        "status": "active"
    },
    
    # Job Training & Certifications
    {
        "course_id": "job_001",
        "title": "Project Management Professional (PMP) Certification Prep",
        "subject": "Job Training",
        "level": "Intermediate",
        "description": "Complete preparation for PMP certification exam. Industry-recognized credential for project managers eligible for college credits.",
        "instructor": "Maria Rodriguez, PMP",
        "duration": "12 weeks",
        "price": 299.00,
        "modules": [
            {
                "module_id": "job_001_m1",
                "title": "Project Management Framework",
                "description": "PMBOK Guide fundamentals and project lifecycle",
                "duration": "3 weeks",
                "topics": ["Project Charter", "Scope Management", "Stakeholder Management", "Integration"]
            },
            {
                "module_id": "job_001_m2",
                "title": "Planning & Execution",
                "description": "Project planning, scheduling, and execution strategies",
                "duration": "3 weeks",
                "topics": ["WBS", "Critical Path", "Resource Allocation", "Risk Management"]
            },
            {
                "module_id": "job_001_m3",
                "title": "Monitoring & Control",
                "description": "Tracking progress and managing changes",
                "duration": "3 weeks",
                "topics": ["Earned Value", "Change Control", "Quality Management", "Communications"]
            },
            {
                "module_id": "job_001_m4",
                "title": "Exam Preparation",
                "description": "Practice tests and exam strategies",
                "duration": "3 weeks",
                "topics": ["Mock Exams", "Test-Taking Strategies", "Review Sessions", "Certification Process"]
            }
        ],
        "prerequisites": ["3 years professional experience recommended"],
        "learning_outcomes": [
            "Master PMBOK Guide 7th Edition",
            "Pass PMP certification exam",
            "Apply project management in real-world scenarios",
            "Eligible for 12 college credits upon certification"
        ],
        "status": "active"
    },
    
    {
        "course_id": "job_002",
        "title": "AWS Cloud Practitioner Certification",
        "subject": "Job Training",
        "level": "Beginner",
        "description": "Amazon Web Services foundational certification. Industry-standard cloud computing credential transferable to college IT programs.",
        "instructor": "David Kim, AWS Solutions Architect",
        "duration": "8 weeks",
        "price": 249.00,
        "modules": [
            {
                "module_id": "job_002_m1",
                "title": "Cloud Fundamentals",
                "description": "Introduction to cloud computing and AWS services",
                "duration": "2 weeks",
                "topics": ["Cloud Concepts", "AWS Global Infrastructure", "Shared Responsibility Model"]
            },
            {
                "module_id": "job_002_m2",
                "title": "Core AWS Services",
                "description": "EC2, S3, RDS, and networking basics",
                "duration": "3 weeks",
                "topics": ["Compute Services", "Storage Services", "Database Services", "Networking"]
            },
            {
                "module_id": "job_002_m3",
                "title": "Security & Billing",
                "description": "AWS security best practices and cost management",
                "duration": "2 weeks",
                "topics": ["IAM", "Security Groups", "Pricing Models", "Cost Optimization"]
            },
            {
                "module_id": "job_002_m4",
                "title": "Certification Prep",
                "description": "Practice exams and certification guidance",
                "duration": "1 week",
                "topics": ["Practice Tests", "Exam Tips", "Certification Process"]
            }
        ],
        "prerequisites": ["Basic IT knowledge helpful but not required"],
        "learning_outcomes": [
            "Understand cloud computing fundamentals",
            "Pass AWS Cloud Practitioner exam",
            "Deploy basic AWS infrastructure",
            "Eligible for 6 college credits in IT programs"
        ],
        "status": "active"
    },
    
    {
        "course_id": "job_003",
        "title": "Certified Digital Marketing Professional",
        "subject": "Job Training",
        "level": "Beginner",
        "description": "Industry-recognized digital marketing certification covering SEO, social media, analytics, and campaign management. Transferable to business degree programs.",
        "instructor": "Jennifer Walsh, Marketing Director",
        "duration": "10 weeks",
        "price": 279.00,
        "modules": [
            {
                "module_id": "job_003_m1",
                "title": "Digital Marketing Foundations",
                "description": "Overview of digital marketing channels and strategy",
                "duration": "2 weeks",
                "topics": ["Marketing Fundamentals", "Customer Journey", "Channel Strategy", "Metrics & KPIs"]
            },
            {
                "module_id": "job_003_m2",
                "title": "SEO & Content Marketing",
                "description": "Search engine optimization and content strategy",
                "duration": "3 weeks",
                "topics": ["Keyword Research", "On-Page SEO", "Link Building", "Content Creation"]
            },
            {
                "module_id": "job_003_m3",
                "title": "Social Media & Paid Advertising",
                "description": "Social platforms and PPC campaigns",
                "duration": "3 weeks",
                "topics": ["Facebook/Instagram Ads", "Google Ads", "Social Media Strategy", "ROI Tracking"]
            },
            {
                "module_id": "job_003_m4",
                "title": "Analytics & Certification",
                "description": "Google Analytics and certification exam",
                "duration": "2 weeks",
                "topics": ["Google Analytics", "Campaign Analysis", "Reporting", "Certification Exam"]
            }
        ],
        "prerequisites": [],
        "learning_outcomes": [
            "Master digital marketing channels",
            "Pass industry certification exam",
            "Launch and manage marketing campaigns",
            "Eligible for 9 college credits in Marketing/Business"
        ],
        "status": "active"
    },
    
    {
        "course_id": "job_004",
        "title": "Certified Data Analyst with Python & SQL",
        "subject": "Job Training",
        "level": "Intermediate",
        "description": "Professional data analysis certification using Python, SQL, and visualization tools. Credits transferable to Data Science degree programs.",
        "instructor": "Dr. Priya Sharma, Data Scientist",
        "duration": "14 weeks",
        "price": 349.00,
        "modules": [
            {
                "module_id": "job_004_m1",
                "title": "Python for Data Analysis",
                "description": "Pandas, NumPy, and data manipulation",
                "duration": "4 weeks",
                "topics": ["Python Basics", "Pandas DataFrames", "NumPy Arrays", "Data Cleaning"]
            },
            {
                "module_id": "job_004_m2",
                "title": "SQL & Databases",
                "description": "Database querying and management",
                "duration": "3 weeks",
                "topics": ["SQL Queries", "Joins", "Aggregations", "Database Design"]
            },
            {
                "module_id": "job_004_m3",
                "title": "Data Visualization",
                "description": "Creating insights with charts and dashboards",
                "duration": "3 weeks",
                "topics": ["Matplotlib", "Seaborn", "Tableau", "Dashboard Design"]
            },
            {
                "module_id": "job_004_m4",
                "title": "Statistical Analysis",
                "description": "Statistics and predictive modeling basics",
                "duration": "2 weeks",
                "topics": ["Descriptive Statistics", "Hypothesis Testing", "Regression", "A/B Testing"]
            },
            {
                "module_id": "job_004_m5",
                "title": "Capstone Project",
                "description": "Real-world data analysis project and certification",
                "duration": "2 weeks",
                "topics": ["Portfolio Project", "Presentation Skills", "Certification Exam"]
            }
        ],
        "prerequisites": ["Basic programming knowledge recommended"],
        "learning_outcomes": [
            "Analyze data with Python and SQL",
            "Create professional data visualizations",
            "Pass industry certification exam",
            "Eligible for 15 college credits in Data Science/Analytics"
        ],
        "status": "active"
    }
]


async def seed_courses():
    """Seed the database with initial courses"""
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    print(f"Connecting to MongoDB: {db_name}")
    
    # Clear existing courses (optional - remove if you want to preserve data)
    # await db.courses.delete_many({})
    # print("Cleared existing courses")
    
    # Insert courses
    for course in COURSES:
        # Check if course already exists
        existing = await db.courses.find_one({"course_id": course["course_id"]}, {"_id": 0})
        if existing:
            print(f"  Course already exists: {course['title']}")
            continue
        
        await db.courses.insert_one(course)
        print(f"  ✓ Created: {course['title']} ({course['subject']})")
    
    # Create indexes
    await db.courses.create_index("course_id", unique=True)
    await db.courses.create_index("subject")
    await db.courses.create_index("level")
    
    await db.enrollments.create_index([("student_email", 1), ("course_id", 1)], unique=True)
    
    print("\n✅ Database seeding complete!")
    print(f"Total courses: {await db.courses.count_documents({'status': 'active'})}")
    
    # Show subjects
    subjects = await db.courses.distinct("subject", {"status": "active"})
    print(f"Subjects available: {', '.join(subjects)}")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(seed_courses())
