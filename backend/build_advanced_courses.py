"""
Advanced Course Builder - Phase 1B
Xavier (The Teacher) - Autonomous Development

Creates 7 strategic courses to reach 30 total:
1. Behavioral Psychology: From Pavlov to Kahneman (Psychology) - $169
2. Economics Fundamentals: Micro, Macro & Behavioral (Economics) - $189
3. Climate Science & Sustainability Solutions (Environmental Science) - $149
4. Music Theory & Composition for Beginners (Music & Arts) - $129
5. Film Analysis: Storytelling Through Cinema (Film & Media) - $139
6. Cybersecurity Fundamentals: Protect Yourself Online (Computer Science) - $199
7. Creative Writing Workshop: Fiction & Memoir (Literature & Writing) - $149

Expanding into Psychology, Economics, Environmental Science, Music, Film.
Designed autonomously while Aria+KEYS improve tools.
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


ADVANCED_COURSES = [
    {
        "course_id": "behavioral_psych_001",
        "title": "Behavioral Psychology: From Pavlov to Kahneman",
        "subject": "Psychology",
        "level": "Intermediate",
        "description": """Discover how the human mind actually works—not how we think it works. From classical conditioning to cognitive biases, explore the psychological principles that govern behavior, decision-making, and learning.

This course bridges classic experiments (Pavlov's dogs, Milgram's obedience, Stanford prison) with modern behavioral economics. You'll understand why we make irrational decisions, how habits form, and how to apply psychology to improve your life and work.

Perfect for anyone curious about human behavior, marketers, educators, UX designers, or aspiring therapists. No psychology background required.""",
        "instructor": "Xavier (The Teacher) - Psychology & Cognitive Science",
        "duration": "6 weeks",
        "price": 169.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Foundations - Classical & Operant Conditioning",
                "description": "How behavior is learned and modified",
                "duration": "2 weeks",
                "topics": [
                    "Pavlov's classical conditioning: Dogs, bells, associations",
                    "Watson's Little Albert experiment: Learned fear",
                    "Operant conditioning: Skinner's reinforcement & punishment",
                    "Schedules of reinforcement: Fixed, variable, ratio, interval",
                    "Shaping behavior through successive approximation",
                    "Applications: Dog training, classroom management, habit formation",
                    "Ethical concerns in behavioral experiments"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Cognitive Revolution & Social Psychology",
                "description": "How thoughts, beliefs, and social context shape behavior",
                "duration": "2 weeks",
                "topics": [
                    "Cognitive revolution: Beyond stimulus-response",
                    "Milgram obedience experiments: Authority and conformity",
                    "Stanford prison experiment: Role and situational power",
                    "Fundamental attribution error: Blaming people vs situations",
                    "Cognitive dissonance: When beliefs conflict with actions",
                    "Social proof and conformity: Asch line experiment",
                    "Bystander effect: Diffusion of responsibility"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Behavioral Economics & Decision-Making",
                "description": "Why we're predictably irrational",
                "duration": "2 weeks",
                "topics": [
                    "Kahneman & Tversky: Prospect theory and loss aversion",
                    "Anchoring bias: First numbers influence decisions",
                    "Availability heuristic: Judging by what's memorable",
                    "Framing effects: How choices are presented matters",
                    "Sunk cost fallacy: Throwing good money after bad",
                    "Choice overload and decision fatigue",
                    "Nudge theory: Designing better choices",
                    "Applying behavioral insights to personal finance and health"
                ]
            }
        ],
        "prerequisites": ["None - curiosity about human behavior"],
        "learning_outcomes": [
            "Explain classical and operant conditioning principles",
            "Identify cognitive biases in decision-making",
            "Analyze famous psychology experiments and their implications",
            "Apply behavioral insights to improve habits and choices",
            "Understand ethical considerations in psychological research",
            "Design nudges and interventions using behavioral science"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "economics_fundamentals_001",
        "title": "Economics Fundamentals: Micro, Macro & Behavioral",
        "subject": "Economics",
        "level": "Beginner",
        "description": """Understand the forces shaping our economy—from individual choices to global markets. This course covers microeconomics (supply, demand, markets), macroeconomics (GDP, inflation, monetary policy), and behavioral economics (why people don't act like rational agents).

Learn to think like an economist: analyzing trade-offs, incentives, and unintended consequences. Understand inflation, interest rates, unemployment, and economic policy debates with real-world examples.

Perfect for students, professionals, investors, or citizens wanting to understand economic news and policy. No math beyond basic algebra required.""",
        "instructor": "Xavier (The Teacher) - Economic Systems Analysis",
        "duration": "7 weeks",
        "price": 189.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Microeconomics - Markets & Pricing",
                "description": "How individual choices create market outcomes",
                "duration": "2 weeks",
                "topics": [
                    "Scarcity, trade-offs, and opportunity cost",
                    "Supply and demand: The invisible hand",
                    "Elasticity: How quantity responds to price changes",
                    "Market equilibrium and surpluses/shortages",
                    "Consumer and producer surplus: Economic welfare",
                    "Price controls: Rent control, minimum wage effects",
                    "Externalities: Pollution, education, vaccines",
                    "Public goods and the tragedy of the commons"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Macroeconomics - The Big Picture",
                "description": "GDP, inflation, unemployment, and economic growth",
                "duration": "3 weeks",
                "topics": [
                    "GDP: Measuring national income and output",
                    "Economic growth: What makes countries rich?",
                    "Unemployment types: Frictional, structural, cyclical",
                    "Inflation: CPI, causes, and consequences",
                    "The business cycle: Recessions and expansions",
                    "Fiscal policy: Government spending and taxation",
                    "Monetary policy: Central banks and interest rates",
                    "The Federal Reserve: How the Fed influences the economy",
                    "International trade: Comparative advantage and protectionism"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Behavioral Economics & Real-World Applications",
                "description": "Why economics isn't just math—it's psychology",
                "duration": "2 weeks",
                "topics": [
                    "Homo economicus vs real human behavior",
                    "Loss aversion in financial decisions",
                    "Mental accounting: Money isn't fungible",
                    "Default effects: Why opt-out beats opt-in",
                    "Cryptocurrency and digital currencies",
                    "Income inequality: Causes and solutions",
                    "Climate economics: Carbon pricing and green policy",
                    "Understanding economic news: Interpreting indicators"
                ]
            }
        ],
        "prerequisites": ["Basic algebra helpful but not required"],
        "learning_outcomes": [
            "Explain supply, demand, and market equilibrium",
            "Analyze macroeconomic indicators: GDP, inflation, unemployment",
            "Understand fiscal and monetary policy tools",
            "Evaluate trade-offs in economic policy decisions",
            "Apply behavioral economics to financial choices",
            "Interpret economic news and policy debates critically"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "climate_science_001",
        "title": "Climate Science & Sustainability Solutions",
        "subject": "Environmental Science",
        "level": "Beginner",
        "description": """Understand the science behind climate change and explore actionable solutions. From greenhouse gases to renewable energy, learn what's really happening to our planet and what individuals, businesses, and governments can do.

This course separates climate facts from myths, explains tipping points and feedback loops, and showcases successful sustainability initiatives. You'll understand carbon footprints, renewable energy technologies, and policy approaches.

Perfect for concerned citizens, students, business leaders, or anyone wanting to understand humanity's defining challenge. No science background required—just concern for the future.""",
        "instructor": "Xavier (The Teacher) - Environmental Systems",
        "duration": "5 weeks",
        "price": 149.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: The Science of Climate Change",
                "description": "What's happening and why we're certain",
                "duration": "2 weeks",
                "topics": [
                    "Greenhouse effect: How CO2 traps heat",
                    "Evidence for warming: Temperature records, ice cores, sea levels",
                    "Attribution science: Why we know it's humans",
                    "Feedback loops: Ice-albedo, methane release, forests",
                    "Tipping points: Amazon, Greenland, AMOC",
                    "Climate models and future projections",
                    "Debunking myths: Solar cycles, volcanic activity, natural variability"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Impacts & Adaptation",
                "description": "How climate change affects us now and in the future",
                "duration": "1 week",
                "topics": [
                    "Extreme weather: Hurricanes, droughts, wildfires",
                    "Sea level rise and coastal flooding",
                    "Ecosystem collapse: Coral reefs, forests, polar ice",
                    "Food security and water scarcity",
                    "Climate refugees and social instability",
                    "Health impacts: Heat stress, disease spread",
                    "Adaptation strategies: Resilient infrastructure, agriculture"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Solutions - Mitigation & Sustainability",
                "description": "Pathways to a livable future",
                "duration": "2 weeks",
                "topics": [
                    "Renewable energy: Solar, wind, hydro, nuclear",
                    "Electric vehicles and transportation transformation",
                    "Carbon capture and negative emissions technologies",
                    "Circular economy: Reduce, reuse, regenerate",
                    "Sustainable agriculture and plant-based diets",
                    "Carbon pricing: Tax vs cap-and-trade",
                    "Individual action: Carbon footprint reduction",
                    "Policy approaches: Paris Agreement, net-zero targets",
                    "Case studies: Denmark, Costa Rica, Bhutan success stories"
                ]
            }
        ],
        "prerequisites": ["None - concern for Earth's future"],
        "learning_outcomes": [
            "Explain greenhouse effect and climate science fundamentals",
            "Evaluate evidence for anthropogenic climate change",
            "Analyze climate impacts across ecosystems and societies",
            "Compare renewable energy technologies and their potential",
            "Design personal and organizational sustainability plans",
            "Assess climate policies and their effectiveness"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "music_theory_001",
        "title": "Music Theory & Composition for Beginners",
        "subject": "Music & Arts",
        "level": "Beginner",
        "description": """Unlock the language of music. Learn to read notation, understand harmony, and compose your own melodies. From scales and chords to song structure and composition techniques, this course makes music theory accessible and practical.

Whether you play an instrument or just love music, you'll understand what makes songs work—why certain chords sound happy, how rhythm creates groove, and how composers craft emotional journeys.

Perfect for aspiring musicians, songwriters, producers, or music lovers wanting deeper appreciation. No musical background required—we start from the very beginning.""",
        "instructor": "Xavier (The Teacher) - Musical Architecture",
        "duration": "6 weeks",
        "price": 129.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Reading Music & Rhythm",
                "description": "The alphabet of music",
                "duration": "2 weeks",
                "topics": [
                    "The staff, clefs, and note names",
                    "Note duration: Whole, half, quarter, eighth notes",
                    "Time signatures: 4/4, 3/4, 6/8 explained",
                    "Rhythm and counting: Developing internal pulse",
                    "Rests and ties: Silence is music too",
                    "Tempo and dynamics: Fast, slow, loud, soft",
                    "Practice: Clapping and reading simple rhythms"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Scales, Intervals & Chords",
                "description": "The building blocks of harmony",
                "duration": "2 weeks",
                "topics": [
                    "Major and minor scales: Happy vs sad",
                    "Intervals: Measuring distance between notes",
                    "Triads: Building chords from scales",
                    "Chord progressions: I-IV-V-I and beyond",
                    "Cadences: Musical punctuation",
                    "Circle of fifths: The map of key relationships",
                    "Modes: Dorian, Mixolydian, and exotic colors",
                    "Ear training: Recognizing intervals and chords by sound"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Composition & Song Structure",
                "description": "Creating your own music",
                "duration": "2 weeks",
                "topics": [
                    "Melody writing: Contour, repetition, variation",
                    "Harmony: Supporting melody with chords",
                    "Song forms: Verse-chorus, AABA, 12-bar blues",
                    "Arrangement: Intro, verse, chorus, bridge, outro",
                    "Tension and resolution: Creating emotional arcs",
                    "Borrowing from genres: Pop, jazz, classical techniques",
                    "Using software: GarageBand, MuseScore, notation tools",
                    "Final project: Compose a 16-bar piece"
                ]
            }
        ],
        "prerequisites": ["None - no musical experience required"],
        "learning_outcomes": [
            "Read standard music notation fluently",
            "Construct major and minor scales and chords",
            "Analyze chord progressions in popular songs",
            "Compose simple melodies and harmonies",
            "Understand song structure and arrangement",
            "Apply music theory to your instrument or voice"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "film_analysis_001",
        "title": "Film Analysis: Storytelling Through Cinema",
        "subject": "Film & Media",
        "level": "Intermediate",
        "description": """Learn to watch films like a filmmaker. Analyze cinematography, editing, sound design, and narrative structure to understand how movies create meaning and emotion. From Hitchcock to Tarantino, classical Hollywood to world cinema.

This course teaches the visual language of film: how camera angles convey power, how cuts control pacing, how sound manipulates emotion. You'll analyze masterpieces and develop a critical eye for cinematic technique.

Perfect for film lovers, aspiring filmmakers, screenwriters, or anyone wanting to appreciate movies at a deeper level. No filmmaking experience required—just love of cinema.""",
        "instructor": "Xavier (The Teacher) - Cinematic Narratives",
        "duration": "6 weeks",
        "price": 139.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Visual Language - Cinematography & Composition",
                "description": "How cameras tell stories",
                "duration": "2 weeks",
                "topics": [
                    "Shot sizes: Close-up, medium, wide, establishing",
                    "Camera angles: Low, high, Dutch tilt meanings",
                    "Camera movement: Pan, tilt, dolly, tracking shots",
                    "Composition: Rule of thirds, leading lines, depth",
                    "Lighting: Three-point, low-key, high-key, natural",
                    "Color theory in film: Mood and symbolism",
                    "Case study: Roger Deakins, Emmanuel Lubezki cinematography"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Editing, Sound & Mise-en-scène",
                "description": "The invisible art of post-production",
                "duration": "2 weeks",
                "topics": [
                    "Continuity editing: Invisible cuts",
                    "Montage theory: Eisenstein and Soviet cinema",
                    "Rhythm and pacing: Fast cuts vs long takes",
                    "Sound design: Diegetic vs non-diegetic sound",
                    "Music and score: Leitmotifs and emotional cues",
                    "Mise-en-scène: Everything in the frame",
                    "Production design and costume as narrative",
                    "Case study: Thelma Schoonmaker, Walter Murch editing"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Narrative Structure & Genres",
                "description": "How stories are built in cinema",
                "duration": "2 weeks",
                "topics": [
                    "Three-act structure: Setup, confrontation, resolution",
                    "Hero's journey: Campbell and Star Wars",
                    "Non-linear narratives: Pulp Fiction, Memento",
                    "Genre conventions: Western, noir, horror, sci-fi",
                    "Auteur theory: Directors as authors",
                    "World cinema: Bergman, Kurosawa, Fellini",
                    "Analyzing themes and symbolism",
                    "Final project: Analyze a film of your choice"
                ]
            }
        ],
        "prerequisites": ["Love of movies and willingness to watch critically"],
        "learning_outcomes": [
            "Analyze cinematography choices and their effects",
            "Understand editing techniques and rhythm",
            "Evaluate sound design and music in storytelling",
            "Identify genre conventions and subversions",
            "Apply auteur theory to director's works",
            "Write critical film analyses with supporting evidence"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "cybersecurity_fundamentals_001",
        "title": "Cybersecurity Fundamentals: Protect Yourself Online",
        "subject": "Computer Science",
        "level": "Beginner",
        "description": """Learn to protect yourself, your data, and your devices in an increasingly dangerous digital world. From password security to phishing attacks, encryption to two-factor authentication, master the fundamentals of cybersecurity.

This practical course covers real threats—ransomware, identity theft, social engineering—and teaches actionable defenses. You'll secure your accounts, recognize scams, protect your privacy, and understand how hackers think.

Perfect for everyone who uses the internet. No technical background required—just devices to protect and data worth securing (which means: everyone).""",
        "instructor": "Xavier (The Teacher) - Digital Security",
        "duration": "5 weeks",
        "price": 199.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Threat Landscape & Attack Vectors",
                "description": "Know your enemy",
                "duration": "1 week",
                "topics": [
                    "Types of cyber threats: Malware, phishing, ransomware, DDoS",
                    "Hackers: Script kiddies, organized crime, nation-states",
                    "Attack surfaces: Web, email, USB, Wi-Fi, social engineering",
                    "Recent major breaches: Lessons learned",
                    "Why you're a target: Data has value",
                    "The CIA triad: Confidentiality, Integrity, Availability"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Personal Security Essentials",
                "description": "Protecting yourself starting today",
                "duration": "2 weeks",
                "topics": [
                    "Password security: Length, uniqueness, managers",
                    "Two-factor authentication (2FA): SMS, app, hardware keys",
                    "Phishing recognition: Email, SMS, voice scams",
                    "Social engineering: How attackers manipulate people",
                    "Secure browsing: HTTPS, VPNs, private browsing",
                    "Wi-Fi safety: Public networks and encryption",
                    "Device security: Updates, antivirus, firewalls",
                    "Backup strategy: 3-2-1 rule for data protection",
                    "Project: Audit and secure your digital life"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Advanced Topics & Career Paths",
                "description": "Going deeper into security",
                "duration": "2 weeks",
                "topics": [
                    "Encryption basics: How HTTPS and TLS work",
                    "Privacy tools: Tor, Signal, encrypted email",
                    "Incident response: What to do when breached",
                    "Security for organizations: Policies, training, tools",
                    "Compliance: GDPR, HIPAA, PCI-DSS basics",
                    "Ethical hacking and penetration testing",
                    "Cybersecurity careers: Analyst, engineer, consultant",
                    "Certifications: Security+, CEH, CISSP pathways",
                    "Final project: Create a personal security plan"
                ]
            }
        ],
        "prerequisites": ["None - basic internet usage"],
        "learning_outcomes": [
            "Identify common cyber threats and attack vectors",
            "Implement strong password and 2FA practices",
            "Recognize phishing and social engineering attempts",
            "Secure devices, networks, and online accounts",
            "Understand encryption and privacy tools",
            "Develop a comprehensive personal security strategy"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "creative_writing_001",
        "title": "Creative Writing Workshop: Fiction & Memoir",
        "subject": "Literature & Writing",
        "level": "Beginner",
        "description": """Find your voice and tell your stories. This workshop-style course teaches the craft of creative writing through practice, feedback, and revision. Write fiction or memoir using techniques from master storytellers.

You'll develop characters, build compelling plots, master dialogue, and refine your prose. Weekly writing prompts, peer feedback, and revision exercises help you improve rapidly. By course end, you'll have completed short stories or memoir chapters ready to share.

Perfect for aspiring novelists, memoirists, bloggers, or anyone with stories to tell. No published work required—just willingness to write and revise.""",
        "instructor": "Xavier (The Teacher) - Narrative Craft",
        "duration": "6 weeks",
        "price": 149.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Craft Fundamentals - Show Don't Tell",
                "description": "The building blocks of good writing",
                "duration": "2 weeks",
                "topics": [
                    "Show don't tell: Concrete details vs abstractions",
                    "Point of view: First, third, omniscient narrators",
                    "Voice: Finding your unique style",
                    "Scene vs summary: When to dramatize",
                    "Dialogue: How people really talk",
                    "Subtext: What's not being said",
                    "Opening lines: Hooking readers immediately",
                    "Writing exercise: 500-word scene using sensory details"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Character & Plot Development",
                "description": "Creating people readers care about",
                "duration": "2 weeks",
                "topics": [
                    "Character development: Wants, needs, flaws",
                    "Backstory: How much to reveal and when",
                    "Character arcs: Transformation through story",
                    "Plot structure: Setup, rising action, climax, resolution",
                    "Conflict types: Internal, external, interpersonal",
                    "Stakes: Why readers should care",
                    "Pacing: Balancing action and reflection",
                    "Writing exercise: Develop three-dimensional character"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Revision & Publishing Your Work",
                "description": "From rough draft to polished piece",
                "duration": "2 weeks",
                "topics": [
                    "First drafts: Permission to be terrible",
                    "Self-editing: Kill your darlings",
                    "Line editing: Tightening prose, cutting fat",
                    "Peer feedback: Giving and receiving criticism",
                    "Revision strategies: Macro to micro",
                    "Publishing options: Traditional, indie, online",
                    "Writing communities and workshops",
                    "Developing a writing habit: Daily practice",
                    "Final project: Complete and revise 2,000-word story"
                ]
            }
        ],
        "prerequisites": ["None - just willingness to write"],
        "learning_outcomes": [
            "Apply 'show don't tell' and craft fundamentals",
            "Develop three-dimensional characters with clear arcs",
            "Structure compelling plots with stakes and conflict",
            "Write authentic dialogue and subtext",
            "Revise and edit your work effectively",
            "Complete polished short stories or memoir chapters"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    }
]


async def create_advanced_courses():
    """Create all 7 advanced courses"""
    print("=" * 70)
    print("ADVANCED COURSES BUILDER - PHASE 1B")
    print("Xavier (The Teacher) - Expanding Catalog to 30 Courses")
    print("=" * 70)
    print()
    
    created_count = 0
    
    for course in ADVANCED_COURSES:
        try:
            result = await db.courses.update_one(
                {"course_id": course["course_id"]},
                {"$set": course},
                upsert=True
            )
            
            if result.upserted_id or result.modified_count:
                created_count += 1
                print(f"✅ {course['title']}")
                print(f"   Subject: {course['subject']} | ${course['price']} | {course['duration']}")
                print()
                
        except Exception as e:
            print(f"❌ Failed: {course['title']}: {e}")
            print()
    
    print("=" * 70)
    print(f"PHASE 1B COMPLETE: {created_count}/7 courses created")
    print("=" * 70)
    print()
    
    return created_count


async def main():
    """Execute advanced course creation"""
    created = await create_advanced_courses()
    
    if created > 0:
        total = 23 + created
        print(f"📚 Xavier Catalog: {total} COURSES")
        print(f"🆕 Phase 1B Added: {created} courses")
        print(f"📊 New Subjects: Psychology, Economics, Environmental Science, Music, Film")
        print(f"🎯 Target: 30 courses (nearly reached)")
        print(f"\n🌐 Continuing autonomous development")
        print(f"⏳ Awaiting Aria+KEYS tool improvements for Phase 2 scaling")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(main())
