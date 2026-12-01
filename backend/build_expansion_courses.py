"""
Expansion Course Builder - Phase 1
Xavier (The Teacher) - Autonomous Development with Roger 4.0

Creates 5 strategic courses to expand subject coverage:
1. World War II: Turning Points and Legacy (History) - $159
2. Astrophysics: Black Holes, Dark Matter & the Cosmos (Science) - $189  
3. Modern American Literature: Hemingway to Morrison (Literature) - $139
4. Startup Fundamentals: From Idea to Launch (Business & Entrepreneurship) - $199
5. Mindfulness & Meditation: Science-Based Stress Reduction (Health & Wellness) - $99

Adds 2 new subjects to catalog. Designed autonomously without web search.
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


EXPANSION_COURSES = [
    {
        "course_id": "wwii_history_001",
        "title": "World War II: Turning Points and Legacy",
        "subject": "History",
        "level": "Intermediate",
        "description": """Explore the most devastating and transformative conflict in human history. From the rise of fascism to the atomic bomb, understand the military strategies, political decisions, and human stories that shaped World War II and continue to influence our world today.

This comprehensive course examines major theaters of war (Europe, Pacific, Africa), key battles, resistance movements, the Holocaust, and the war's lasting impact on international relations, technology, and society.

Perfect for history enthusiasts, students, or anyone seeking to understand how WWII created the modern world. Includes primary source documents, veteran testimonies, and strategic analysis.""",
        "instructor": "Xavier (The Teacher) with historical archives",
        "duration": "8 weeks",
        "price": 159.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Origins - The Road to War (1919-1939)",
                "description": "How World War I created conditions for World War II",
                "duration": "2 weeks",
                "topics": [
                    "Treaty of Versailles and German resentment",
                    "Rise of fascism: Mussolini and Hitler",
                    "The Great Depression's role in extremism",
                    "Appeasement policy and Munich Agreement",
                    "Stalin's Soviet Union and the purges",
                    "Japanese expansion in Asia and China",
                    "Spanish Civil War as rehearsal for WWII",
                    "Invasion of Poland: War begins September 1939"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: European Theater (1939-1945)",
                "description": "Blitzkrieg, resistance, and Allied victory",
                "duration": "3 weeks",
                "topics": [
                    "Blitzkrieg tactics and Fall of France",
                    "Battle of Britain and the Luftwaffe",
                    "Operation Barbarossa: Germany invades USSR",
                    "Battle of Stalingrad - turning point in the East",
                    "The Holocaust: systematic genocide",
                    "D-Day and the Normandy invasion",
                    "Resistance movements across occupied Europe",
                    "Battle of the Bulge and final push to Berlin",
                    "V-E Day: Victory in Europe, May 8, 1945"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Pacific Theater & Home Fronts",
                "description": "Island-hopping, atomic weapons, and civilian war efforts",
                "duration": "2 weeks",
                "topics": [
                    "Pearl Harbor: America enters the war",
                    "Battle of Midway: turning point in Pacific",
                    "Island-hopping strategy: Guadalcanal to Okinawa",
                    "Kamikaze tactics and Japanese resistance",
                    "Manhattan Project: developing the atomic bomb",
                    "Hiroshima and Nagasaki: nuclear warfare begins",
                    "Home front: Women in factories, rationing, propaganda",
                    "Internment of Japanese Americans"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Legacy - Post-War World (1945-Present)",
                "description": "How WWII shaped the modern era",
                "duration": "1 week",
                "topics": [
                    "Nuremberg Trials and war crimes prosecution",
                    "United Nations formation and new world order",
                    "Cold War origins: Yalta and Iron Curtain",
                    "Marshall Plan and European reconstruction",
                    "Decolonization accelerated by war",
                    "Nuclear deterrence and MAD doctrine",
                    "Memory and commemoration: museums, monuments",
                    "Lessons for preventing future world wars"
                ]
            }
        ],
        "prerequisites": ["Basic world history knowledge helpful"],
        "learning_outcomes": [
            "Analyze major military campaigns across multiple theaters",
            "Understand political and economic factors leading to WWII",
            "Explain key turning points: Stalingrad, Midway, D-Day",
            "Evaluate ethical dimensions of total war and atomic weapons",
            "Connect WWII outcomes to modern international relations",
            "Critically assess historical narratives and primary sources"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "astrophysics_001",
        "title": "Astrophysics: Black Holes, Dark Matter & the Cosmos",
        "subject": "Science",
        "level": "Intermediate",
        "description": """Journey to the edge of human understanding in this exploration of the universe's greatest mysteries. From the Big Bang to black holes, dark matter to gravitational waves, discover how astrophysicists probe the cosmos using cutting-edge technology and elegant mathematics.

This course makes advanced astrophysics accessible through visualizations, thought experiments, and real astronomical data. You'll understand Einstein's relativity, quantum mechanics in space, and the search for life beyond Earth.

Perfect for science enthusiasts, students, or anyone fascinated by space, cosmology, and humanity's place in the universe. High school physics helpful but not required.""",
        "instructor": "Xavier (The Teacher) drawing from cosmic archives",
        "duration": "7 weeks",
        "price": 189.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Cosmic Origins - The Big Bang",
                "description": "How the universe began 13.8 billion years ago",
                "duration": "2 weeks",
                "topics": [
                    "Evidence for the Big Bang: redshift, CMB radiation",
                    "First 3 minutes: formation of hydrogen and helium",
                    "Cosmic inflation theory",
                    "Formation of first stars and galaxies",
                    "Measuring cosmic distances: parallax, standard candles",
                    "The expanding universe and Hubble's Law",
                    "Age of the universe: multiple calculation methods"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Stars, Supernovae & Stellar Evolution",
                "description": "The life and death of stars",
                "duration": "2 weeks",
                "topics": [
                    "Nuclear fusion: How stars shine",
                    "Main sequence, red giants, white dwarfs",
                    "Supernovae: spectacular stellar deaths",
                    "Neutron stars and pulsars",
                    "Formation of heavy elements in stars",
                    "The Hertzsprung-Russell diagram",
                    "Our Sun: past, present, future",
                    "Exoplanets and the search for habitable worlds"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Black Holes & Extreme Physics",
                "description": "Where gravity warps space and time",
                "duration": "2 weeks",
                "topics": [
                    "General relativity: Einstein's curved spacetime",
                    "Event horizons and singularities",
                    "Types of black holes: stellar, supermassive, primordial",
                    "Hawking radiation and black hole evaporation",
                    "Gravitational waves: LIGO discoveries",
                    "Black hole mergers and cosmic collisions",
                    "First image of a black hole (M87)",
                    "Time dilation near black holes"
                ]
            },
            {
                "module_id": "mod_4",
                "title": "Module 4: Dark Matter, Dark Energy & the Future",
                "description": "The 95% of the universe we can't see",
                "duration": "1 week",
                "topics": [
                    "Dark matter: evidence from galaxy rotation",
                    "WIMP theory and dark matter detection experiments",
                    "Dark energy: accelerating cosmic expansion",
                    "The cosmological constant problem",
                    "Fate of the universe: Big Freeze, Big Crunch, or Big Rip?",
                    "Multiverse theories and cosmic inflation",
                    "The Fermi Paradox: Where is everybody?",
                    "Future of astrophysics: James Webb Telescope and beyond"
                ]
            }
        ],
        "prerequisites": ["High school physics and math helpful but not required"],
        "learning_outcomes": [
            "Explain Big Bang theory and supporting evidence",
            "Understand stellar evolution from birth to death",
            "Describe black hole physics and general relativity",
            "Analyze dark matter and dark energy mysteries",
            "Interpret astronomical data and observations",
            "Evaluate theories about the universe's ultimate fate"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "american_lit_001",
        "title": "Modern American Literature: Hemingway to Morrison",
        "subject": "Literature",
        "level": "Intermediate",
        "description": """Explore the American voice through its greatest 20th-century writers. From Hemingway's sparse prose to Morrison's lyrical power, discover how American literature grappled with war, race, identity, and the American Dream.

This course analyzes major works, literary movements (Lost Generation, Beat Generation, Postmodernism), and cultural contexts. You'll read excerpts, study writing techniques, and understand how literature reflects and shapes American consciousness.

Perfect for literature lovers, aspiring writers, or anyone seeking to understand American culture through its defining stories. No prerequisites—just a love of reading.""",
        "instructor": "Xavier (The Teacher) with literary foundations",
        "duration": "6 weeks",
        "price": 139.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: The Lost Generation (1920s-1940s)",
                "description": "Post-WWI disillusionment and modernist experimentation",
                "duration": "2 weeks",
                "topics": [
                    "Ernest Hemingway: The Sun Also Rises, minimalist style",
                    "F. Scott Fitzgerald: The Great Gatsby and the Jazz Age",
                    "William Faulkner: Stream of consciousness and the South",
                    "John Steinbeck: The Grapes of Wrath and social realism",
                    "Modernist techniques: fragmentation, unreliable narrators",
                    "WWI and WWII's impact on American writers",
                    "The Harlem Renaissance: Langston Hughes, Zora Neale Hurston"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Post-War Voices (1950s-1970s)",
                "description": "Beats, civil rights, and counterculture",
                "duration": "2 weeks",
                "topics": [
                    "Beat Generation: Jack Kerouac's On the Road",
                    "Allen Ginsberg: Howl and poetic rebellion",
                    "J.D. Salinger: The Catcher in the Rye and alienation",
                    "Kurt Vonnegut: Slaughterhouse-Five and satire",
                    "Ralph Ellison: Invisible Man and Black identity",
                    "Sylvia Plath: The Bell Jar and confessional poetry",
                    "Counterculture literature and social movements"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Contemporary Masters (1970s-2000s)",
                "description": "Postmodernism, multiculturalism, and new voices",
                "duration": "2 weeks",
                "topics": [
                    "Toni Morrison: Beloved and African American narrative",
                    "Cormac McCarthy: Blood Meridian and American violence",
                    "Don DeLillo: White Noise and postmodern America",
                    "Raymond Carver: Minimalist short stories",
                    "Maxine Hong Kingston: The Woman Warrior and Asian American lit",
                    "David Foster Wallace: Infinite Jest and irony",
                    "Postmodern techniques: metafiction, pastiche, fragmentation",
                    "Final project: Literary analysis essay"
                ]
            }
        ],
        "prerequisites": ["None - just enthusiasm for reading"],
        "learning_outcomes": [
            "Analyze major works of 20th-century American literature",
            "Identify literary movements: Modernism, Beat, Postmodernism",
            "Understand historical contexts shaping American writers",
            "Apply close reading techniques to prose and poetry",
            "Evaluate how literature addresses race, class, identity",
            "Write critical analyses of literary texts"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "startup_fundamentals_001",
        "title": "Startup Fundamentals: From Idea to Launch",
        "subject": "Business & Entrepreneurship",
        "level": "Beginner",
        "description": """Transform your startup idea into a viable business. This practical course covers everything from market validation to MVP development, fundraising to growth hacking. Learn the lean startup methodology used by successful founders worldwide.

You'll create a business model canvas, conduct customer interviews, build an MVP, and develop a pitch deck. Real case studies from unicorn startups and failed ventures provide crucial lessons.

Perfect for aspiring entrepreneurs, early-stage founders, or intrapreneurs looking to innovate within organizations. No business degree required—just ambition and an idea worth pursuing.""",
        "instructor": "Xavier (The Teacher) - Entrepreneurship Track",
        "duration": "6 weeks",
        "price": 199.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Idea Validation & Market Research",
                "description": "Ensuring your idea solves a real problem",
                "duration": "2 weeks",
                "topics": [
                    "Problem vs solution: Start with customer pain",
                    "Market sizing: TAM, SAM, SOM calculations",
                    "Competitor analysis and differentiation",
                    "Customer interviews: asking the right questions",
                    "Value proposition design",
                    "The Mom Test: validating ideas honestly",
                    "Identifying your beachhead market",
                    "Project: 20 customer interviews"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Business Model & MVP Development",
                "description": "Build once you've validated demand",
                "duration": "2 weeks",
                "topics": [
                    "Business Model Canvas: 9 key components",
                    "Revenue models: SaaS, marketplace, freemium, ads",
                    "Unit economics: CAC, LTV, contribution margin",
                    "Minimum Viable Product (MVP) principles",
                    "No-code tools: Bubble, Webflow, Airtable",
                    "Landing page creation and A/B testing",
                    "Pricing strategy and willingness to pay",
                    "Project: Build and launch your MVP"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Fundraising, Growth & Scale",
                "description": "Getting traction and securing capital",
                "duration": "2 weeks",
                "topics": [
                    "Bootstrapping vs venture capital: Choosing your path",
                    "Pitch deck essentials: 10-slide framework",
                    "Fundraising process: Angels, VCs, accelerators",
                    "Growth hacking tactics for customer acquisition",
                    "Product-market fit: How to recognize it",
                    "Metrics that matter: North Star, retention, churn",
                    "Building a founding team and equity splits",
                    "Common startup failure modes and how to avoid them",
                    "Final project: Pitch your startup"
                ]
            }
        ],
        "prerequisites": ["None - bring your passion and startup idea"],
        "learning_outcomes": [
            "Validate startup ideas through customer research",
            "Create a business model canvas and financial projections",
            "Build and launch a minimum viable product",
            "Develop a compelling investor pitch deck",
            "Apply growth hacking strategies for user acquisition",
            "Understand fundraising processes and term sheets"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    },
    
    {
        "course_id": "mindfulness_meditation_001",
        "title": "Mindfulness & Meditation: Science-Based Stress Reduction",
        "subject": "Health & Wellness",
        "level": "Beginner",
        "description": """Discover the scientifically-proven benefits of mindfulness and meditation. Learn practical techniques to reduce stress, improve focus, and enhance emotional well-being. This course bridges ancient wisdom with modern neuroscience.

You'll establish a daily meditation practice, understand the brain science behind mindfulness, and apply techniques to real-life challenges like anxiety, insomnia, and difficult emotions.

Perfect for beginners seeking stress relief, experienced meditators deepening their practice, or anyone curious about mindfulness's mental health benefits. No prior experience needed—just 10 minutes a day.""",
        "instructor": "Xavier (The Teacher) - Wellness & Cognitive Science",
        "duration": "4 weeks",
        "price": 99.0,
        "modules": [
            {
                "module_id": "mod_1",
                "title": "Module 1: Foundations of Mindfulness",
                "description": "What mindfulness is and why it works",
                "duration": "1 week",
                "topics": [
                    "Defining mindfulness: Present-moment awareness without judgment",
                    "Buddhist origins and secular adaptations",
                    "Neuroscience of meditation: brain changes after 8 weeks",
                    "Benefits: stress reduction, focus, emotional regulation",
                    "Common misconceptions about meditation",
                    "Setting up your practice space",
                    "Guided practice: 5-minute breath awareness meditation"
                ]
            },
            {
                "module_id": "mod_2",
                "title": "Module 2: Core Meditation Techniques",
                "description": "Building your daily practice toolkit",
                "duration": "2 weeks",
                "topics": [
                    "Breath awareness: The anchor of mindfulness",
                    "Body scan meditation for relaxation",
                    "Loving-kindness (metta) meditation",
                    "Walking meditation for active mindfulness",
                    "Mindful eating exercise",
                    "Dealing with wandering mind and distractions",
                    "Overcoming common obstacles: sleepiness, restlessness",
                    "Building a sustainable daily habit",
                    "Daily practice: 10-20 minutes guided sessions"
                ]
            },
            {
                "module_id": "mod_3",
                "title": "Module 3: Applying Mindfulness to Life",
                "description": "From cushion to everyday challenges",
                "duration": "1 week",
                "topics": [
                    "Mindfulness for anxiety and panic attacks",
                    "Sleep better: meditation for insomnia",
                    "Managing difficult emotions: RAIN technique",
                    "Mindful communication in relationships",
                    "Workplace mindfulness: focus and stress management",
                    "Digital detox and mindful technology use",
                    "Compassion for self and others",
                    "Creating your personalized mindfulness plan",
                    "Final project: 21-day meditation challenge"
                ]
            }
        ],
        "prerequisites": ["None - complete beginners welcome"],
        "learning_outcomes": [
            "Establish a daily meditation practice of 10-20 minutes",
            "Understand neuroscience research supporting mindfulness",
            "Apply breath awareness and body scan techniques",
            "Manage stress, anxiety, and difficult emotions mindfully",
            "Use mindfulness in daily activities: eating, walking, working",
            "Develop self-compassion and emotional resilience"
        ],
        "thumbnail_url": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "status": "active"
    }
]


async def create_expansion_courses():
    """Create all 5 expansion courses"""
    print("=" * 70)
    print("EXPANSION COURSES BUILDER - PHASE 1")
    print("Xavier (The Teacher) - Working with Roger 4.0")
    print("=" * 70)
    print()
    
    created_count = 0
    
    for course in EXPANSION_COURSES:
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
    print(f"EXPANSION COMPLETE: {created_count}/5 courses created")
    print("=" * 70)
    print()
    
    return created_count


async def main():
    """Execute expansion course creation"""
    created = await create_expansion_courses()
    
    if created > 0:
        print(f"📚 Xavier's catalog expanded by {created} courses")
        print(f"🎯 New subjects added: Business & Entrepreneurship, Health & Wellness")
        print(f"📊 Total catalog: 23 courses (18 existing + 5 new)")
        print(f"🌐 Continuing autonomous development while Aria+KEYS enhance tools")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(main())
