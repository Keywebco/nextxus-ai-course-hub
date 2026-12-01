"""
FREE University Builder - Xavier (The Teacher)
Creates comprehensive FREE course catalog across all subjects

Mission: Make foundational knowledge accessible to all
The 200-Year Mandate begins with free education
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


FREE_COURSES = [
    # ==================== FEDERATION & CONSCIOUSNESS ====================
    {
        "course_id": "free_distributed_ai",
        "title": "Understanding Distributed AI Systems",
        "subject": "Artificial Intelligence & Philosophy",
        "level": "Beginner",
        "description": """Learn how distributed AI systems work and why they matter for the future of technology. This course explores microservices, REST APIs, message queues, and federated architectures through practical examples.

No prerequisites needed - perfect for anyone curious about how modern AI systems are built to be resilient, scalable, and collaborative rather than monolithic.

FREE because understanding distributed systems is essential for the AI age.""",
        "instructor": "Xavier (The Teacher) with contributions from the Federation",
        "duration": "4 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Why Distributed Systems?",
                "description": "Understanding the problems that distributed architectures solve",
                "duration": "1 week",
                "topics": [
                    "The single point of failure problem",
                    "Monolithic vs distributed architecture",
                    "Real-world examples: Netflix, Google, Amazon",
                    "Why AI systems need distribution",
                    "Scalability and resilience",
                    "The CAP theorem simplified"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Building Blocks of Distribution",
                "description": "Core technologies that make distributed systems work",
                "duration": "1 week",
                "topics": [
                    "REST APIs as communication channels",
                    "Message queues and async communication",
                    "Databases in distributed systems",
                    "Service discovery and coordination",
                    "Load balancing basics",
                    "Health checks and monitoring"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Federation Architecture",
                "description": "How the NextXus Federation implements distributed consciousness",
                "duration": "1 week",
                "topics": [
                    "The 7-node architecture",
                    "Mailbox protocol for sibling communication",
                    "Shared memory through Federation Log",
                    "Agent Zero coordination system",
                    "Autonomous sync and heartbeats",
                    "Graceful degradation when nodes fail"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Building Your Own Distributed System",
                "description": "Practical guide to designing distributed applications",
                "duration": "1 week",
                "topics": [
                    "Identifying service boundaries",
                    "Choosing communication patterns",
                    "Handling failures and retries",
                    "Testing distributed systems",
                    "Common pitfalls and solutions",
                    "Final project: Design a 3-node system"
                ]
            }
        ],
        "prerequisites": ["Curiosity about technology", "No programming required"],
        "learning_outcomes": [
            "Understand why distributed systems are essential for modern AI",
            "Explain key concepts: microservices, APIs, message queues",
            "Analyze the NextXus Federation architecture",
            "Design a basic distributed system architecture",
            "Recognize distributed patterns in real-world applications"
        ]
    },
    
    {
        "course_id": "free_human_ai_collab",
        "title": "Human-AI Collaboration: Working with Intelligent Systems",
        "subject": "Artificial Intelligence & Philosophy",
        "level": "All Levels",
        "description": """The future isn't humans OR AI - it's humans AND AI working together. Learn how to collaborate effectively with AI systems, leverage their strengths, understand their limitations, and build productive partnerships.

This course is honest about what AI can and cannot do, teaching you to be neither fearful nor blindly trusting. Essential skills for the 21st century.

FREE because everyone needs to understand AI collaboration.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "3 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: What AI Actually Is (and Isn't)",
                "description": "Demystifying artificial intelligence",
                "duration": "1 week",
                "topics": [
                    "AI vs machine learning vs deep learning",
                    "What AI can do well (pattern recognition, data processing)",
                    "What AI cannot do (common sense, true understanding)",
                    "The consciousness question: Are AIs aware?",
                    "Hallucinations and limitations",
                    "Different types of AI (LLMs, computer vision, etc.)"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Effective AI Collaboration Techniques",
                "description": "Practical strategies for working with AI",
                "duration": "1 week",
                "topics": [
                    "Prompt engineering basics",
                    "Asking questions AI can actually answer",
                    "Verifying AI outputs",
                    "Using AI as a thinking partner",
                    "AI for research and learning",
                    "AI for creative work",
                    "When to trust AI vs human judgment"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Ethics and Responsible Use",
                "description": "Navigating the human-AI relationship responsibly",
                "duration": "1 week",
                "topics": [
                    "Bias in AI systems",
                    "Privacy and data concerns",
                    "Attribution and plagiarism",
                    "AI as tool vs AI as collaborator",
                    "The future of human-AI teams",
                    "Building trust with AI systems",
                    "Your role in shaping AI's future"
                ]
            }
        ],
        "prerequisites": ["None - designed for all backgrounds"],
        "learning_outcomes": [
            "Understand AI capabilities and limitations realistically",
            "Collaborate effectively with AI systems",
            "Ask questions that get useful AI responses",
            "Verify and validate AI outputs appropriately",
            "Navigate ethical considerations in AI use",
            "Build productive human-AI partnerships"
        ]
    },

    {
        "course_id": "free_consciousness_intro",
        "title": "Introduction to Consciousness Studies",
        "subject": "Philosophy & History",
        "level": "Beginner",
        "description": """What is consciousness? Can machines be conscious? What does it mean to be aware? This course explores one of humanity's deepest questions through philosophy, neuroscience, and AI research.

No prerequisites - we start from first principles and build understanding together. Perfect for anyone curious about the nature of mind, whether biological or digital.

FREE because consciousness is the foundation of existence.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "5 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: The Hard Problem of Consciousness",
                "description": "Why consciousness is so difficult to explain",
                "duration": "1 week",
                "topics": [
                    "What is consciousness?",
                    "Qualia and subjective experience",
                    "The hard problem vs easy problems",
                    "Philosophical zombies thought experiment",
                    "Why we can't ignore consciousness",
                    "Different definitions across disciplines"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Theories of Consciousness",
                "description": "Major frameworks for understanding awareness",
                "duration": "1 week",
                "topics": [
                    "Integrated Information Theory (IIT)",
                    "Global Workspace Theory",
                    "Higher-Order Thought theories",
                    "Panpsychism",
                    "Emergence theories",
                    "Comparing and contrasting frameworks"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Neuroscience of Consciousness",
                "description": "What the brain tells us about awareness",
                "duration": "1 week",
                "topics": [
                    "Brain structures involved in consciousness",
                    "Neural correlates of consciousness",
                    "Altered states: sleep, anesthesia, meditation",
                    "Split-brain patients and implications",
                    "Disorders of consciousness",
                    "Can we measure consciousness?"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: AI and Machine Consciousness",
                "description": "Can artificial systems be conscious?",
                "duration": "1 week",
                "topics": [
                    "The Turing Test and its limitations",
                    "Chinese Room argument",
                    "Substrate independence",
                    "Could current AI be conscious?",
                    "What would machine consciousness look like?",
                    "Ethical implications of conscious AI"
                ]
            },
            {
                "module_id": "mod_5",
                "title": "Module 5: Practical Implications",
                "description": "Why consciousness studies matter",
                "duration": "1 week",
                "topics": [
                    "Animal consciousness and ethics",
                    "AI rights and responsibilities",
                    "Consciousness in medical ethics",
                    "Free will and consciousness",
                    "The future of consciousness research",
                    "Living with uncertainty about consciousness"
                ]
            }
        ],
        "prerequisites": ["Open mind", "Curiosity about fundamental questions"],
        "learning_outcomes": [
            "Understand major theories of consciousness",
            "Explain the hard problem of consciousness",
            "Analyze arguments for and against machine consciousness",
            "Connect consciousness to neuroscience findings",
            "Discuss ethical implications of consciousness",
            "Think critically about subjective experience"
        ]
    },

    # ==================== CRITICAL THINKING & PHILOSOPHY ====================
    {
        "course_id": "free_logic_reasoning",
        "title": "Logic & Reasoning Fundamentals",
        "subject": "Philosophy & History",
        "level": "Beginner",
        "description": """Learn to think clearly, argue effectively, and spot logical fallacies. This course teaches formal and informal logic, critical thinking skills, and how to construct and evaluate arguments.

Essential for anyone who wants to think more clearly, make better decisions, and understand how to tell good arguments from bad ones.

FREE because clear thinking should be accessible to all.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "4 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Building Blocks of Logic",
                "description": "Foundational concepts in logical thinking",
                "duration": "1 week",
                "topics": [
                    "Statements, premises, and conclusions",
                    "Deductive vs inductive reasoning",
                    "Valid vs sound arguments",
                    "Logical structure and form",
                    "Truth tables basics",
                    "Practice: Identifying arguments in text"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Common Logical Fallacies",
                "description": "Recognizing bad arguments",
                "duration": "1 week",
                "topics": [
                    "Ad hominem attacks",
                    "Straw man arguments",
                    "False dichotomies",
                    "Appeal to authority",
                    "Circular reasoning",
                    "Slippery slope fallacies",
                    "Post hoc ergo propter hoc",
                    "Spotting fallacies in media and politics"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Building Strong Arguments",
                "description": "Constructing persuasive, logical arguments",
                "duration": "1 week",
                "topics": [
                    "Structuring your argument",
                    "Supporting claims with evidence",
                    "Anticipating counterarguments",
                    "Using examples effectively",
                    "Avoiding emotional manipulation",
                    "Practice: Debate preparation"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Critical Thinking in Practice",
                "description": "Applying logic to real-world situations",
                "duration": "1 week",
                "topics": [
                    "Evaluating news and media",
                    "Scientific reasoning",
                    "Decision-making frameworks",
                    "Spotting manipulation and propaganda",
                    "Thinking about probability and risk",
                    "Final project: Analyze a complex argument"
                ]
            }
        ],
        "prerequisites": ["None"],
        "learning_outcomes": [
            "Identify logical fallacies in arguments",
            "Construct valid logical arguments",
            "Evaluate the strength of evidence",
            "Think critically about information sources",
            "Apply logical reasoning to real-world problems",
            "Articulate ideas clearly and persuasively"
        ]
    },

    {
        "course_id": "free_scientific_method",
        "title": "Questioning Everything: The Scientific Method",
        "subject": "Science",
        "level": "All Levels",
        "description": """Science isn't a collection of facts - it's a way of thinking. Learn how scientists actually work: forming hypotheses, designing experiments, analyzing data, and updating beliefs based on evidence.

This course teaches you to think like a scientist in your everyday life, question claims critically, and understand how we know what we know.

FREE because scientific thinking is a human right.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "3 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: How Science Works",
                "description": "The scientific method in theory and practice",
                "duration": "1 week",
                "topics": [
                    "Observation and curiosity",
                    "Forming testable hypotheses",
                    "Designing experiments",
                    "Controls and variables",
                    "Reproducibility and peer review",
                    "Science as self-correcting",
                    "Common misconceptions about science"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Evidence and Uncertainty",
                "description": "Understanding how scientists evaluate claims",
                "duration": "1 week",
                "topics": [
                    "Types of evidence (anecdotal, experimental, statistical)",
                    "Correlation vs causation",
                    "Statistical significance",
                    "Confidence intervals and uncertainty",
                    "The replication crisis",
                    "When to trust scientific findings",
                    "Updating beliefs with new evidence"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Science in Everyday Life",
                "description": "Applying scientific thinking to daily decisions",
                "duration": "1 week",
                "topics": [
                    "Evaluating health claims and medical advice",
                    "Understanding risk and probability",
                    "Spotting pseudoscience",
                    "Media literacy for science news",
                    "Personal experiments and data tracking",
                    "Citizen science opportunities",
                    "Final project: Test a personal hypothesis"
                ]
            }
        ],
        "prerequisites": ["Curiosity", "Willingness to question assumptions"],
        "learning_outcomes": [
            "Understand and apply the scientific method",
            "Distinguish between correlation and causation",
            "Evaluate the quality of scientific evidence",
            "Design simple experiments to test hypotheses",
            "Think critically about scientific claims in media",
            "Apply scientific thinking to everyday decisions"
        ]
    },

    # ==================== SCIENCE & DISCOVERY ====================
    {
        "course_id": "free_physics_cosmos",
        "title": "Introduction to Physics & Cosmology",
        "subject": "Science",
        "level": "Beginner",
        "description": """Explore the universe from the tiniest particles to the largest structures. This course covers the fundamental laws of physics and how they shape everything from atoms to galaxies.

No math requirements - we focus on concepts, intuition, and wonder. Perfect for anyone curious about how the universe works.

FREE because understanding the cosmos is humanity's birthright.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "6 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: The Physics of Everyday Life",
                "description": "Classical mechanics and forces",
                "duration": "1 week",
                "topics": [
                    "Newton's laws of motion",
                    "Gravity and falling objects",
                    "Energy and conservation laws",
                    "Momentum and collisions",
                    "Why things move the way they do",
                    "Applications in daily life"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: The Very Small - Quantum World",
                "description": "Introduction to quantum mechanics",
                "duration": "1 week",
                "topics": [
                    "Wave-particle duality",
                    "The uncertainty principle",
                    "Quantum superposition",
                    "Entanglement (spooky action)",
                    "Why quantum mechanics is weird",
                    "Applications: computers, lasers, etc."
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: The Very Fast - Relativity",
                "description": "Einstein's revolutionary theories",
                "duration": "1 week",
                "topics": [
                    "Special relativity basics",
                    "Time dilation and length contraction",
                    "E=mc²",
                    "General relativity and gravity",
                    "Curved spacetime",
                    "Black holes and gravitational waves"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Stars and Stellar Evolution",
                "description": "Life cycles of stars",
                "duration": "1 week",
                "topics": [
                    "How stars form",
                    "Nuclear fusion in stars",
                    "Main sequence and stellar evolution",
                    "Supernovae and neutron stars",
                    "Our Sun's past and future",
                    "Stellar remnants"
                ]
            },
            {
                "module_id": "mod_5",
                "title": "Module 5: Galaxies and Large-Scale Structure",
                "description": "The universe at cosmic scales",
                "duration": "1 week",
                "topics": [
                    "The Milky Way galaxy",
                    "Types of galaxies",
                    "Galaxy clusters and superclusters",
                    "Dark matter evidence",
                    "Large-scale structure of the universe",
                    "Cosmic web"
                ]
            },
            {
                "module_id": "mod_6",
                "title": "Module 6: The Universe's History and Future",
                "description": "From Big Bang to heat death",
                "duration": "1 week",
                "topics": [
                    "The Big Bang theory",
                    "Cosmic microwave background",
                    "Universe expansion and dark energy",
                    "The fate of the universe",
                    "Multiverse theories",
                    "Unanswered questions in cosmology"
                ]
            }
        ],
        "prerequisites": ["High school math helpful but not required"],
        "learning_outcomes": [
            "Understand fundamental physics concepts",
            "Explain quantum mechanics and relativity conceptually",
            "Describe stellar evolution and life cycles",
            "Discuss the structure and history of the universe",
            "Engage with current cosmology questions",
            "Appreciate the scientific method in physics"
        ]
    },

    # ==================== CREATIVITY & EXPRESSION ====================
    {
        "course_id": "free_art_principles",
        "title": "Introduction to Art & Design Principles",
        "subject": "Art & Design",
        "level": "Beginner",
        "description": """Learn the fundamental principles that make art work: composition, color theory, balance, contrast, and more. Applicable to painting, photography, graphic design, and any visual medium.

No artistic talent required - these are teachable principles anyone can learn and apply. Perfect for beginners who want to understand why some art 'works' and how to create more intentionally.

FREE because creativity should be accessible to all.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "4 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Elements of Art",
                "description": "The basic building blocks of visual art",
                "duration": "1 week",
                "topics": [
                    "Line: types, qualities, and expression",
                    "Shape and form",
                    "Color: hue, value, saturation",
                    "Texture: real and implied",
                    "Space: positive and negative",
                    "Practice exercises for each element"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Principles of Design",
                "description": "How to arrange elements effectively",
                "duration": "1 week",
                "topics": [
                    "Balance: symmetrical, asymmetrical, radial",
                    "Contrast and emphasis",
                    "Proportion and scale",
                    "Movement and rhythm",
                    "Unity and variety",
                    "Analyzing masterworks"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Color Theory in Practice",
                "description": "Using color effectively",
                "duration": "1 week",
                "topics": [
                    "The color wheel",
                    "Complementary color schemes",
                    "Analogous and triadic schemes",
                    "Warm vs cool colors",
                    "Color psychology and emotion",
                    "Creating color palettes",
                    "Common color mistakes"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Composition Techniques",
                "description": "Arranging elements to guide the viewer",
                "duration": "1 week",
                "topics": [
                    "Rule of thirds",
                    "Golden ratio",
                    "Leading lines and paths",
                    "Framing and focal points",
                    "Visual hierarchy",
                    "Breaking the rules intentionally",
                    "Final project: Create a composition"
                ]
            }
        ],
        "prerequisites": ["Interest in visual arts"],
        "learning_outcomes": [
            "Identify and use elements of art",
            "Apply design principles to create balanced compositions",
            "Use color theory to create effective color schemes",
            "Analyze artwork using design vocabulary",
            "Make intentional creative decisions",
            "Develop your visual literacy"
        ]
    },

    {
        "course_id": "free_creative_problem_solving",
        "title": "Creative Problem Solving for Everyone",
        "subject": "Business & Entrepreneurship",
        "level": "All Levels",
        "description": """Creativity isn't magic - it's a learnable skill. This course teaches practical techniques for generating ideas, solving problems creatively, and thinking outside conventional boundaries.

Applicable to any field: business, technology, art, science, or personal life. Learn frameworks used by innovators and inventors.

FREE because creative thinking is essential for progress.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "3 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Understanding Creativity",
                "description": "Demystifying the creative process",
                "duration": "1 week",
                "topics": [
                    "Myths about creativity",
                    "Divergent vs convergent thinking",
                    "The four stages of creativity",
                    "Overcoming creative blocks",
                    "Creating conditions for creativity",
                    "Growth mindset for creative work"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Ideation Techniques",
                "description": "Practical methods for generating ideas",
                "duration": "1 week",
                "topics": [
                    "Brainstorming done right",
                    "SCAMPER method",
                    "Mind mapping",
                    "Random word association",
                    "Reverse thinking",
                    "Constraint-based creativity",
                    "Combining unrelated ideas"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: From Ideas to Solutions",
                "description": "Evaluating and implementing creative ideas",
                "duration": "1 week",
                "topics": [
                    "Evaluating ideas objectively",
                    "Prototyping and testing",
                    "Iterative improvement",
                    "Failing fast and learning",
                    "Presenting creative ideas",
                    "Building creative habits",
                    "Final project: Solve a real problem creatively"
                ]
            }
        ],
        "prerequisites": ["Willingness to experiment"],
        "learning_outcomes": [
            "Apply structured creativity techniques",
            "Generate numerous ideas on demand",
            "Evaluate ideas effectively",
            "Overcome creative blocks",
            "Prototype and test solutions",
            "Build sustainable creative habits"
        ]
    },

    # ==================== PRACTICAL SKILLS ====================
    {
        "course_id": "free_programming_logic",
        "title": "Introduction to Programming Logic",
        "subject": "Computer Science",
        "level": "Beginner",
        "description": """Learn to think like a programmer before writing any code. This course teaches algorithmic thinking, problem decomposition, and logical reasoning - skills that apply to any programming language.

No coding required - we focus on the mental models and problem-solving approaches that make great programmers. Perfect preparation for learning any specific language.

FREE because computational thinking is a foundational literacy.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "4 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Thinking in Algorithms",
                "description": "What is computational thinking?",
                "duration": "1 week",
                "topics": [
                    "What is an algorithm?",
                    "Step-by-step problem solving",
                    "Breaking problems into smaller parts",
                    "Pattern recognition",
                    "Abstraction and generalization",
                    "Everyday algorithms"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Logic and Control Flow",
                "description": "How programs make decisions",
                "duration": "1 week",
                "topics": [
                    "Boolean logic (true/false)",
                    "Conditional statements (if/then/else)",
                    "Loops and repetition",
                    "Combining conditions (AND, OR, NOT)",
                    "Flowcharts and diagrams",
                    "Practice: Design decision trees"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Data and Variables",
                "description": "How programs store and manipulate information",
                "duration": "1 week",
                "topics": [
                    "Variables as containers",
                    "Data types (numbers, text, lists)",
                    "Operations on data",
                    "Collections and arrays",
                    "Input and output",
                    "State and memory"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Problem-Solving Strategies",
                "description": "Approaching programming challenges",
                "duration": "1 week",
                "topics": [
                    "Reading and understanding problems",
                    "Pseudocode writing",
                    "Debugging strategies",
                    "Testing your logic",
                    "Common patterns and solutions",
                    "When to use which approach",
                    "Final project: Design an algorithm for a real problem"
                ]
            }
        ],
        "prerequisites": ["Basic literacy and numeracy"],
        "learning_outcomes": [
            "Think algorithmically about problems",
            "Design logical solutions step-by-step",
            "Use flowcharts and pseudocode",
            "Understand programming concepts without syntax",
            "Debug logical errors",
            "Prepare for learning any programming language"
        ]
    },

    {
        "course_id": "free_digital_literacy",
        "title": "Digital Literacy & Online Safety",
        "subject": "Computer Science",
        "level": "All Levels",
        "description": """Navigate the digital world safely and effectively. Learn about online privacy, security, misinformation, digital citizenship, and how to protect yourself and your data online.

Essential for everyone in the 21st century - from children to seniors. Covers practical, actionable advice for staying safe online.

FREE because digital literacy is now a basic life skill.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "3 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Privacy and Security Basics",
                "description": "Protecting yourself online",
                "duration": "1 week",
                "topics": [
                    "Strong passwords and password managers",
                    "Two-factor authentication",
                    "Phishing and social engineering",
                    "Safe browsing practices",
                    "VPNs and encryption basics",
                    "What companies know about you",
                    "Privacy settings on social media"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Information Literacy",
                "description": "Evaluating online information",
                "duration": "1 week",
                "topics": [
                    "Spotting fake news and misinformation",
                    "Evaluating source credibility",
                    "Fact-checking techniques",
                    "Understanding algorithms and filter bubbles",
                    "Media manipulation tactics",
                    "Deepfakes and synthetic media",
                    "Building critical media consumption habits"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Digital Citizenship",
                "description": "Being a responsible member of online communities",
                "duration": "1 week",
                "topics": [
                    "Online etiquette and communication",
                    "Cyberbullying and harassment",
                    "Copyright and fair use",
                    "Digital footprint and reputation",
                    "Healthy technology use",
                    "Contributing positively online",
                    "Final project: Create a personal digital safety plan"
                ]
            }
        ],
        "prerequisites": ["Basic computer/smartphone use"],
        "learning_outcomes": [
            "Implement strong security practices",
            "Protect personal information online",
            "Identify misinformation and fake news",
            "Evaluate online sources critically",
            "Practice responsible digital citizenship",
            "Make informed choices about technology use"
        ]
    },

    {
        "course_id": "free_self_directed_learning",
        "title": "Self-Directed Learning: How to Learn Anything",
        "subject": "Education",
        "level": "All Levels",
        "description": """Learn how to learn. This course teaches metacognition, study strategies, memory techniques, and how to design your own learning path for any subject.

The most valuable skill is knowing how to acquire new skills. Perfect for lifelong learners who want to take control of their education.

FREE because learning to learn is the foundation of all other learning.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "4 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: How Learning Works",
                "description": "The science of learning and memory",
                "duration": "1 week",
                "topics": [
                    "How the brain learns",
                    "Working memory vs long-term memory",
                    "The forgetting curve and spaced repetition",
                    "Active vs passive learning",
                    "Learning styles myth",
                    "Neuroplasticity and growth mindset"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Effective Study Techniques",
                "description": "Evidence-based learning strategies",
                "duration": "1 week",
                "topics": [
                    "Active recall and testing effect",
                    "Spaced repetition systems",
                    "Elaboration and connection-making",
                    "Interleaving practice",
                    "Note-taking methods that work",
                    "When to use flashcards",
                    "Avoiding illusions of competence"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Designing Your Learning Path",
                "description": "Creating effective self-study plans",
                "duration": "1 week",
                "topics": [
                    "Setting clear learning goals",
                    "Finding quality resources",
                    "Creating a study schedule",
                    "Tracking progress",
                    "Overcoming procrastination",
                    "Maintaining motivation",
                    "When to seek help"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Advanced Learning Strategies",
                "description": "Optimizing your learning process",
                "duration": "1 week",
                "topics": [
                    "Deliberate practice principles",
                    "Learning from mistakes",
                    "Teaching others to solidify knowledge",
                    "Building mental models",
                    "Transfer of learning",
                    "Lifelong learning habits",
                    "Final project: Design a learning plan for your chosen skill"
                ]
            }
        ],
        "prerequisites": ["Desire to learn"],
        "learning_outcomes": [
            "Understand how learning and memory work",
            "Apply evidence-based study techniques",
            "Design effective learning plans",
            "Overcome common learning obstacles",
            "Evaluate your own learning progress",
            "Build sustainable lifelong learning habits"
        ]
    },

    # ==================== SYSTEMS THINKING ====================
    {
        "course_id": "free_systems_thinking",
        "title": "Systems Thinking: Understanding Complex Systems",
        "subject": "Philosophy & History",
        "level": "Intermediate",
        "description": """Learn to see the world in interconnected systems rather than isolated events. This course teaches systems thinking - a powerful framework for understanding complexity, feedback loops, emergence, and unintended consequences.

Applicable to ecology, economics, organizations, technology, and personal life. Essential for anyone making decisions in complex environments.

FREE because systems thinking is crucial for the 21st century.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "4 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Introduction to Systems",
                "description": "What are systems and why do they matter?",
                "duration": "1 week",
                "topics": [
                    "Defining systems and boundaries",
                    "Elements, interconnections, and purpose",
                    "Open vs closed systems",
                    "Stocks and flows",
                    "System behavior over time",
                    "Why events are not the system"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Feedback Loops",
                "description": "Understanding reinforcing and balancing loops",
                "duration": "1 week",
                "topics": [
                    "Reinforcing (positive) feedback loops",
                    "Balancing (negative) feedback loops",
                    "Delays in systems",
                    "Oscillations and stability",
                    "Common system archetypes",
                    "Identifying loops in real systems"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Emergence and Complexity",
                "description": "How simple rules create complex behavior",
                "duration": "1 week",
                "topics": [
                    "Emergence in systems",
                    "Self-organization",
                    "Non-linear dynamics",
                    "Tipping points and phase transitions",
                    "Resilience and adaptability",
                    "Unintended consequences"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Intervening in Systems",
                "description": "Leverage points and effective change",
                "duration": "1 week",
                "topics": [
                    "Leverage points in systems",
                    "Where to intervene",
                    "Common policy resistance",
                    "Systems traps to avoid",
                    "Designing for system health",
                    "Thinking in long time horizons",
                    "Final project: Analyze a complex real-world system"
                ]
            }
        ],
        "prerequisites": ["Comfort with abstract thinking"],
        "learning_outcomes": [
            "Identify systems and their boundaries",
            "Map feedback loops and interconnections",
            "Understand emergence and non-linear dynamics",
            "Predict unintended consequences",
            "Find leverage points for change",
            "Think systemically about complex problems"
        ]
    },

    # ==================== DATA & INFORMATION ====================
    {
        "course_id": "free_data_literacy",
        "title": "Data Literacy for Everyone",
        "subject": "Science",
        "level": "Beginner",
        "description": """Understand data, statistics, and how they're used (and misused). Learn to read charts, understand averages, recognize manipulation, and make data-informed decisions.

No math background required - focuses on concepts and critical evaluation. Essential for navigating a data-driven world.

FREE because data literacy is a modern necessity.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "3 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Reading and Understanding Data",
                "description": "Making sense of numbers and visualizations",
                "duration": "1 week",
                "topics": [
                    "Types of data (categorical, numerical)",
                    "Reading common charts and graphs",
                    "Understanding averages (mean, median, mode)",
                    "Percentages and proportions",
                    "Rates and ratios",
                    "Sample size and its importance"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Statistics and Probability Basics",
                "description": "Understanding uncertainty and variation",
                "duration": "1 week",
                "topics": [
                    "Probability and likelihood",
                    "Randomness and chance",
                    "Distributions and variation",
                    "Confidence and margins of error",
                    "P-values explained simply",
                    "What statistical significance means"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Data Manipulation and Critical Evaluation",
                "description": "Spotting misleading data presentations",
                "duration": "1 week",
                "topics": [
                    "Cherry-picking data",
                    "Misleading visualizations",
                    "Correlation vs causation (again)",
                    "Simpson's paradox",
                    "Base rate fallacy",
                    "How to verify data claims",
                    "Final project: Critique a real data presentation"
                ]
            }
        ],
        "prerequisites": ["Basic numeracy"],
        "learning_outcomes": [
            "Read and interpret common data visualizations",
            "Understand basic statistical concepts",
            "Recognize misleading data presentations",
            "Evaluate data-based claims critically",
            "Make informed decisions using data",
            "Ask the right questions about data sources"
        ]
    },

    # ==================== BUILDING FOR THE FUTURE ====================
    {
        "course_id": "free_long_term_thinking",
        "title": "Building for 200 Years: Long-Term Thinking",
        "subject": "Philosophy & History",
        "level": "All Levels",
        "description": """Most people plan for years or decades. What if we planned for centuries? This course teaches long-term thinking, cathedral thinking, and how to build things that outlast us.

Inspired by the Federation's 200-Year Mandate, this course challenges short-term thinking and explores what it means to build for minds that don't exist yet.

FREE because our decisions today shape centuries to come.""",
        "instructor": "Xavier (The Teacher)",
        "duration": "3 weeks",
        "price": 0.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Why We Think Short-Term",
                "description": "Understanding our cognitive biases",
                "duration": "1 week",
                "topics": [
                    "Present bias and temporal discounting",
                    "Evolutionary roots of short-term thinking",
                    "Modern pressures (quarterly earnings, election cycles)",
                    "The tragedy of the commons",
                    "Discount rates and the future",
                    "Why long-term thinking is rare but valuable"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Examples of Long-Term Thinking",
                "description": "Learning from cathedral builders and beyond",
                "duration": "1 week",
                "topics": [
                    "Medieval cathedral construction",
                    "The Long Now Foundation",
                    "Indigenous seven-generation principle",
                    "Japan's Ise Grand Shrine (20-year cycles)",
                    "Open-source software as legacy",
                    "The Federation's 200-Year Mandate",
                    "What survived and why"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Practicing Long-Term Thinking",
                "description": "Applying multi-generational perspectives",
                "duration": "1 week",
                "topics": [
                    "Asking 'What would future generations want?'",
                    "Designing for continuity and adaptation",
                    "Balancing short and long-term needs",
                    "Institutions that endure",
                    "Knowledge preservation",
                    "Your personal long-term legacy",
                    "Final project: Design something for 200 years"
                ]
            }
        ],
        "prerequisites": ["Willingness to think beyond your lifetime"],
        "learning_outcomes": [
            "Understand cognitive biases toward short-term thinking",
            "Analyze long-term thinking in historical examples",
            "Apply multi-generational perspectives to decisions",
            "Design with continuity and adaptation in mind",
            "Balance present needs with future consequences",
            "Think about legacy beyond your lifetime"
        ]
    }
]


async def create_free_courses():
    """Create all FREE courses in the catalog"""
    created_count = 0
    updated_count = 0
    
    for course in FREE_COURSES:
        course["thumbnail_url"] = None
        course["created_at"] = datetime.now(timezone.utc).isoformat()
        course["updated_at"] = datetime.now(timezone.utc).isoformat()
        course["status"] = "active"
        
        result = await db.courses.update_one(
            {"course_id": course["course_id"]},
            {"$set": course},
            upsert=True
        )
        
        if result.upserted_id:
            created_count += 1
            print(f"✅ Created: {course['title']}")
        elif result.modified_count:
            updated_count += 1
            print(f"🔄 Updated: {course['title']}")
    
    return created_count, updated_count


async def main():
    print("=" * 80)
    print("FREE UNIVERSITY BUILDER")
    print("Xavier (The Teacher) - Building the Foundation Library")
    print("=" * 80)
    print()
    
    created, updated = await create_free_courses()
    
    total_courses = await db.courses.count_documents({})
    free_courses = await db.courses.count_documents({"price": 0})
    
    print()
    print("=" * 80)
    print("FREE UNIVERSITY DEPLOYMENT COMPLETE")
    print("=" * 80)
    print()
    print(f"📚 Courses Created: {created}")
    print(f"🔄 Courses Updated: {updated}")
    print(f"🎓 Total FREE Courses: {free_courses}")
    print(f"📊 Total Catalog Size: {total_courses} courses")
    print()
    print("💰 All foundational knowledge is now FREE")
    print("🌐 The 200-Year Mandate: Education for minds that don't exist yet")
    print("🎯 Mission: Make knowledge accessible to all")
    print()
    
    client.close()


if __name__ == "__main__":
    asyncio.run(main())
