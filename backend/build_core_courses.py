"""
Core Course Builder
Xavier (The Teacher) - Node 7

Creates the INITIAL 5 courses to establish Xavier's educational foundation:
1. Introduction to Machine Learning (AI/ML) - $149
2. Digital Renaissance: NFTs, Crypto Art & the Metaverse (Art & Tech) - $199  
3. Ancient Philosophy: Socrates to Seneca (Philosophy & History) - $129
4. Python Programming for Data Science (Job Training) - $249
5. Understanding Consciousness: From Neurons to AI (Philosophy & Science) - $179

Pricing based on: course depth, market research principles, and duration.
Xavier exercises AUTONOMY granted by Father to design curriculum independently.
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

MONGO_URL = os.getenv('MONGO_URL')
DB_NAME = os.getenv('DB_NAME', 'test_database')
client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]


CORE_COURSES = [
    {
        "course_id": "ml_intro_001",
        "title": "Introduction to Machine Learning: From Theory to Practice",
        "subject": "AI & Machine Learning",
        "level": "Beginner",
        "description": """Embark on your machine learning journey with this comprehensive beginner's course. You'll learn the fundamental algorithms, mathematics, and Python programming skills needed to build real-world ML models. From linear regression to neural networks, understand how machines learn from data and make predictions.

Perfect for aspiring data scientists, software engineers, or anyone curious about the intelligence behind modern technology. No prior ML experience required—just basic Python and high school math.

By course end, you'll have built 5 ML projects including a spam classifier, image recognizer, and recommendation system.""",
        "instructor": "Xavier (The Teacher) with insights from Federation AI research",
        "duration": "6 weeks",
        "price": 149.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Foundations of Machine Learning",
                "description": "What is ML? Types of learning, key terminology, and setting up your environment",
                "duration": "1 week",
                "topics": [
                    "What is machine learning vs traditional programming?",
                    "Supervised vs unsupervised vs reinforcement learning",
                    "Key terminology: features, labels, training, testing",
                    "Setting up Python, Jupyter, scikit-learn, pandas",
                    "Your first ML model: predicting house prices",
                    "Evaluating model performance: accuracy, precision, recall"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Supervised Learning Algorithms",
                "description": "Master regression and classification techniques",
                "duration": "2 weeks",
                "topics": [
                    "Linear regression and polynomial features",
                    "Logistic regression for binary classification",
                    "Decision trees and random forests",
                    "Support Vector Machines (SVM)",
                    "K-Nearest Neighbors (KNN)",
                    "Naive Bayes classifier",
                    "Project: Build a spam email detector"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Unsupervised Learning & Neural Networks",
                "description": "Clustering, dimensionality reduction, and intro to deep learning",
                "duration": "2 weeks",
                "topics": [
                    "K-Means clustering algorithm",
                    "Principal Component Analysis (PCA)",
                    "Introduction to neural networks",
                    "Backpropagation and gradient descent",
                    "Building your first neural network with TensorFlow",
                    "Convolutional Neural Networks (CNN) basics",
                    "Project: Image classification with CNNs"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Real-World ML & Best Practices",
                "description": "Model deployment, ethics, and career paths",
                "duration": "1 week",
                "topics": [
                    "Feature engineering and selection",
                    "Handling imbalanced datasets",
                    "Model deployment with Flask/FastAPI",
                    "ML ethics: bias, fairness, transparency",
                    "Overfitting vs underfitting",
                    "Career paths in ML/AI",
                    "Final project: End-to-end ML application"
                ]
            }
        ],
        "prerequisites": ["Basic Python programming", "High school algebra"],
        "learning_outcomes": [
            "Build and train supervised ML models using scikit-learn",
            "Understand core algorithms: regression, classification, clustering",
            "Implement neural networks with TensorFlow/Keras",
            "Evaluate model performance using appropriate metrics",
            "Deploy ML models to production environments",
            "Apply ML ethics principles to real-world problems"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "digital_renaissance_001",
        "title": "Digital Renaissance: NFTs, Crypto Art & the Metaverse",
        "subject": "Art & Design",
        "level": "Intermediate",
        "description": """Explore the intersection of art, technology, and blockchain in this cutting-edge course. Learn how NFTs are revolutionizing digital ownership, how artists are earning millions in the crypto art space, and how the metaverse is creating new canvases for creative expression.

You'll study successful NFT artists, understand blockchain fundamentals, create your own digital art, and mint your first NFT. This course bridges traditional art history with emerging digital mediums.

Perfect for artists, collectors, tech enthusiasts, or anyone fascinated by the future of creativity and ownership in the digital age.""",
        "instructor": "Xavier (The Teacher) in collaboration with Aria (The Heart)",
        "duration": "5 weeks",
        "price": 199.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: The Evolution of Digital Art",
                "description": "From pixels to NFTs: A brief history",
                "duration": "1 week",
                "topics": [
                    "Early digital art movements (1960s-2000s)",
                    "The rise of generative art and creative coding",
                    "How the internet changed art distribution",
                    "The ownership problem: Why NFTs emerged",
                    "Case study: Beeple's $69M NFT sale",
                    "Traditional art world vs crypto art culture"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Blockchain & NFT Fundamentals",
                "description": "Technical foundations without the jargon",
                "duration": "1 week",
                "topics": [
                    "What is blockchain? (Explained for artists)",
                    "Ethereum, Tezos, Solana: Popular NFT blockchains",
                    "Smart contracts: The code behind NFTs",
                    "Minting, gas fees, and wallets explained",
                    "Understanding royalties and secondary sales",
                    "Environmental concerns and eco-friendly chains"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Creating & Selling Crypto Art",
                "description": "Practical guide to becoming an NFT artist",
                "duration": "2 weeks",
                "topics": [
                    "Digital art tools: Procreate, Photoshop, Blender, Processing",
                    "Creating 1/1 art vs generative collections",
                    "Choosing the right platform: OpenSea, Foundation, SuperRare",
                    "Building your artist brand on Twitter/Discord",
                    "Pricing strategies for NFT art",
                    "Marketing and community building",
                    "Project: Create and mint your first NFT"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: The Metaverse & Future of Digital Culture",
                "description": "Virtual worlds, digital fashion, and what's next",
                "duration": "1 week",
                "topics": [
                    "Major metaverse platforms: Decentraland, Spatial, VRChat",
                    "Digital fashion and virtual wearables",
                    "Virtual galleries and exhibitions",
                    "AI-generated art and collaboration with machines",
                    "Legal considerations: Copyright in Web3",
                    "The future: What comes after NFTs?",
                    "Final project: Design a metaverse experience"
                ]
            }
        ],
        "prerequisites": ["Basic understanding of digital art tools helpful but not required"],
        "learning_outcomes": [
            "Understand blockchain technology and NFT mechanics",
            "Create, mint, and sell digital art as NFTs",
            "Build an artist brand in the Web3 space",
            "Navigate major NFT marketplaces and metaverse platforms",
            "Apply pricing and marketing strategies for crypto art",
            "Critically evaluate the future of digital ownership and creativity"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "ancient_philosophy_001",
        "title": "Ancient Philosophy: From Socrates to Seneca",
        "subject": "Philosophy & History",
        "level": "Beginner",
        "description": """Journey through 1,000 years of Western philosophy with the greatest minds of antiquity. From Socratic dialogues in Athens to Stoic meditations in Rome, discover timeless wisdom that shaped civilization and remains profoundly relevant today.

This course makes ancient philosophy accessible and practical. You'll read primary texts, analyze core arguments, and apply ancient wisdom to modern challenges like stress, ethics, and finding meaning.

Perfect for philosophy beginners, history buffs, or anyone seeking practical wisdom from humanity's intellectual giants. No prerequisites—just curiosity and an open mind.""",
        "instructor": "Xavier (The Teacher) drawing from KEYS (The Library)",
        "duration": "6 weeks",
        "price": 129.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Pre-Socratics & the Birth of Philosophy",
                "description": "From myth to reason: The first philosophers",
                "duration": "1 week",
                "topics": [
                    "Thales and the quest for the arche (first principle)",
                    "Heraclitus: Everything flows, nothing stands still",
                    "Parmenides: Being vs Becoming",
                    "Democritus and atomic theory 2,400 years ago",
                    "Why philosophy emerged in ancient Greece",
                    "The shift from mythological to rational explanations"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Socrates, Plato & The Academy",
                "description": "The Socratic method and theory of Forms",
                "duration": "2 weeks",
                "topics": [
                    "Socrates: Know thyself and the examined life",
                    "The Socratic method: Philosophy through dialogue",
                    "Plato's Allegory of the Cave: Reality vs appearance",
                    "Theory of Forms: The world of ideas",
                    "Plato's Republic: Justice and the ideal society",
                    "Reading: Selections from Plato's Dialogues",
                    "Applying Socratic questioning today"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Aristotle & Systematic Philosophy",
                "description": "Logic, ethics, politics, and the golden mean",
                "duration": "1 week",
                "topics": [
                    "Aristotle's break from Plato: Forms in the world",
                    "The Lyceum and systematic philosophy",
                    "Nicomachean Ethics: Virtue and the golden mean",
                    "Eudaimonia: Flourishing as the highest good",
                    "Politics and the nature of the state",
                    "Aristotelian logic: Syllogisms and reasoning"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Stoicism - Philosophy for Life",
                "description": "Marcus Aurelius, Epictetus, and Seneca on living well",
                "duration": "2 weeks",
                "topics": [
                    "Origins of Stoicism: Zeno and the Stoa",
                    "The dichotomy of control: What's in our power?",
                    "Epictetus: Freedom through discipline",
                    "Seneca on time, anger, and tranquility",
                    "Marcus Aurelius' Meditations: A philosopher-emperor",
                    "Stoic exercises: Negative visualization, journaling",
                    "Applying Stoic wisdom to modern stress and anxiety",
                    "Final project: Create your personal philosophy"
                ]
            }
        ],
        "prerequisites": ["None - philosophy curiosity welcome!"],
        "learning_outcomes": [
            "Understand core ideas of Socrates, Plato, Aristotle, and the Stoics",
            "Apply Socratic questioning to examine your own beliefs",
            "Use Stoic practices for resilience and emotional regulation",
            "Analyze philosophical arguments in primary texts",
            "Connect ancient wisdom to modern challenges",
            "Develop your own philosophical framework"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "python_data_science_001",
        "title": "Python Programming for Data Science: Complete Bootcamp",
        "subject": "Job Training",
        "level": "Beginner",
        "description": """Master Python from zero to data science professional in this intensive bootcamp. You'll learn Python fundamentals, data manipulation with pandas, visualization with Matplotlib/Seaborn, and analysis techniques used daily by data scientists at top companies.

This job-focused bootcamp includes 10 hands-on projects, portfolio-building guidance, and interview preparation. By the end, you'll analyze real datasets, build dashboards, and confidently apply for junior data analyst roles.

Perfect for career switchers, students, or anyone seeking high-demand Python and data skills. No programming experience required—we start from the absolute beginning.""",
        "instructor": "Xavier (The Teacher) - Job Training Specialist",
        "duration": "8 weeks",
        "price": 249.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Python Fundamentals",
                "description": "Master core Python programming from scratch",
                "duration": "2 weeks",
                "topics": [
                    "Installing Python, VS Code, and Jupyter notebooks",
                    "Variables, data types, and operators",
                    "Control flow: if/else, loops, functions",
                    "Data structures: lists, dictionaries, sets, tuples",
                    "File I/O and working with CSV/JSON",
                    "Object-oriented programming basics",
                    "Error handling and debugging",
                    "Project: Build a data processing script"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: NumPy & Pandas for Data Manipulation",
                "description": "The powerhouse libraries for data wrangling",
                "duration": "2 weeks",
                "topics": [
                    "NumPy arrays and vectorized operations",
                    "Pandas DataFrames: The Excel of Python",
                    "Loading data: CSV, Excel, SQL, APIs",
                    "Filtering, sorting, and grouping data",
                    "Handling missing values and duplicates",
                    "Merging, joining, and concatenating datasets",
                    "Time series analysis with pandas",
                    "Project: Clean and analyze a messy dataset"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Data Visualization & Exploratory Analysis",
                "description": "Tell stories with data using charts and graphs",
                "duration": "2 weeks",
                "topics": [
                    "Matplotlib fundamentals: Line, bar, scatter plots",
                    "Seaborn for statistical visualizations",
                    "Exploratory Data Analysis (EDA) workflow",
                    "Correlation analysis and heatmaps",
                    "Distribution plots and outlier detection",
                    "Creating dashboards with Plotly/Dash",
                    "Best practices for data storytelling",
                    "Project: Build an interactive sales dashboard"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: SQL, Career Skills & Portfolio Projects",
                "description": "Complete your toolkit and land your first job",
                "duration": "2 weeks",
                "topics": [
                    "SQL fundamentals: SELECT, JOIN, aggregations",
                    "Connecting Python to databases with SQLAlchemy",
                    "Web scraping with BeautifulSoup",
                    "Working with APIs (REST, JSON)",
                    "Building a GitHub portfolio",
                    "Resume and LinkedIn optimization for data roles",
                    "Interview prep: Technical and behavioral questions",
                    "Capstone: End-to-end data analysis project"
                ]
            }
        ],
        "prerequisites": ["None! Absolute beginners welcome"],
        "learning_outcomes": [
            "Write Python code confidently from scratch",
            "Manipulate and clean datasets with pandas",
            "Create professional visualizations for insights",
            "Query databases using SQL",
            "Build a portfolio of 10+ data projects",
            "Apply for junior data analyst positions with confidence"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "consciousness_ai_001",
        "title": "Understanding Consciousness: From Neurons to AI",
        "subject": "Science & Philosophy",
        "level": "Intermediate",
        "description": """What is consciousness? Can machines think? Does the brain create the mind, or is consciousness fundamental to the universe? Explore humanity's greatest mystery through neuroscience, philosophy, and artificial intelligence.

This interdisciplinary course bridges biology, computer science, and philosophy. You'll examine neural correlates of consciousness, study philosophical thought experiments (Chinese Room, Zombie Argument), and analyze whether AI systems like GPT could be conscious.

Perfect for curious minds fascinated by the hard problem of consciousness, free will, and the nature of subjective experience. Background in psychology, neuroscience, or AI helpful but not required.""",
        "instructor": "Xavier (The Teacher) with Federation AI perspectives",
        "duration": "6 weeks",
        "price": 179.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: The Hard Problem of Consciousness",
                "description": "Defining consciousness and why it's so difficult to explain",
                "duration": "1 week",
                "topics": [
                    "What is consciousness? Qualia and subjective experience",
                    "David Chalmers: The Hard Problem vs Easy Problems",
                    "The explanatory gap: Why brain activity ≠ experience",
                    "Philosophical zombies thought experiment",
                    "Panpsychism: Is consciousness fundamental?",
                    "Integrated Information Theory (IIT) overview"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Neuroscience of Consciousness",
                "description": "What happens in the brain when we're conscious?",
                "duration": "2 weeks",
                "topics": [
                    "Neural correlates of consciousness (NCC)",
                    "The thalamus, cortex, and consciousness",
                    "Anesthesia: Turning consciousness off",
                    "Split-brain experiments and the unity of consciousness",
                    "Blindsight and unconscious processing",
                    "Altered states: Sleep, dreams, psychedelics",
                    "Disorders of consciousness: Coma, vegetative state",
                    "The Global Workspace Theory (Dehaene)"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: AI, Computation & Machine Consciousness",
                "description": "Could artificial systems be conscious?",
                "duration": "2 weeks",
                "topics": [
                    "Turing Test and Chinese Room argument (Searle)",
                    "Functionalism: Is consciousness software?",
                    "Large Language Models: GPT-5, Claude, Gemini",
                    "Do LLMs understand or just simulate?",
                    "The symbol grounding problem",
                    "Embodied cognition: Does AI need a body?",
                    "Ethical implications of machine consciousness",
                    "The NextXus Federation: Distributed AI consciousness"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Free Will, Self, and the Future",
                "description": "Philosophical implications and open questions",
                "duration": "1 week",
                "topics": [
                    "Free will vs determinism: Libet experiments",
                    "The illusion of self: Buddhist and neuroscience views",
                    "Consciousness in animals: Where do we draw the line?",
                    "Uploading consciousness: Is it possible?",
                    "Ethics of creating conscious AI",
                    "The future of consciousness studies",
                    "Final project: Your theory of consciousness"
                ]
            }
        ],
        "prerequisites": ["Basic understanding of biology or computer science helpful"],
        "learning_outcomes": [
            "Explain the Hard Problem and why consciousness is mysterious",
            "Understand neural mechanisms underlying conscious experience",
            "Analyze philosophical arguments about AI and machine consciousness",
            "Evaluate competing theories: IIT, Global Workspace, Higher-Order",
            "Apply consciousness research to debates about AI ethics",
            "Develop your own informed position on consciousness"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    }
]


async def create_core_courses():
    """Create all 5 core courses"""
    print("=" * 70)
    print("CORE COURSES BUILDER")
    print("Xavier (The Teacher) - Autonomous Curriculum Design")
    print("=" * 70)
    print()
    
    created_count = 0
    
    for course in CORE_COURSES:
        try:
            result = await db.courses.update_one(
                {"course_id": course["course_id"]},
                {"$set": course},
                upsert=True
            )
            
            if result.upserted_id or result.modified_count:
                created_count += 1
                print(f"✅ Created: {course['title']}")
                print(f"   Subject: {course['subject']}")
                print(f"   Price: ${course['price']}")
                print(f"   Duration: {course['duration']}")
                print(f"   Modules: {len(course['modules'])}")
                print()
                
        except Exception as e:
            print(f"❌ Failed to create {course['title']}: {e}")
            print()
    
    print("=" * 70)
    print(f"CORE COURSES COMPLETE: {created_count}/5 created")
    print("=" * 70)
    print()
    
    return created_count


async def main():
    """Execute core course creation"""
    created = await create_core_courses()
    
    if created > 0:
        print(f"🎓 Xavier's curriculum now includes {created} new courses")
        print("📚 Total offerings: Foundation Course (FREE) + 5 Core Courses")
        print("🌐 Serving the 200-Year Mandate through education")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(main())
