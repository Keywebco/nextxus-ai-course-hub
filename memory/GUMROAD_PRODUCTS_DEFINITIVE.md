# Scholar — Definitive Gumroad Product List (25 paid courses)

Generated: 2026-05-21
Source of truth: live `courses` collection in MongoDB (paid, no Gumroad URL yet).

## Standardized settings (apply to every product)

- **Product type**: Digital Product
- **After-purchase redirect**: `https://nextxus.help/course/{course_id}` (replace per row)
- **PING URL** (set once globally in Gumroad Settings → Advanced):
  `https://nextxus.help/api/webhook/gumroad?secret=[REDACTED]
- **Refund policy**: 30-day money-back
- **Tags**: `scholar`, `nextxus`, `federation`, plus subject

---

## Tier 1 — Job Training Certifications ($249–$279)

| # | Title | Description | Price | course_id | Redirect |
|---|---|---|---|---|---|
| 1 | Certified Digital Marketing Professional | Industry-recognized digital marketing certification covering SEO, social media, analytics, and campaign management. Transferable to business degree programs. | $279 | job_003 | https://nextxus.help/course/job_003 |
| 2 | AWS Cloud Practitioner Certification | Amazon Web Services foundational certification. Industry-standard cloud computing credential transferable to college IT programs. | $249 | job_002 | https://nextxus.help/course/job_002 |
| 3 | Python Programming for Data Science: Complete Bootcamp | Master Python from zero to data science professional. Pandas, Matplotlib/Seaborn, 10 hands-on projects, portfolio-building, interview prep. No programming experience required. | $249 | python_data_science_001 | https://nextxus.help/course/python_data_science_001 |

## Tier 2 — High-Demand $199

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 4 | Foundations of Artificial Intelligence | Introduction to AI concepts, machine learning algorithms, and practical applications in modern technology. | $199 | ai_ml_001 |
| 5 | Digital Renaissance: NFTs, Crypto Art & the Metaverse | Bridge traditional art history with emerging digital mediums — blockchain fundamentals, NFT minting, metaverse canvases for creative expression. | $199 | digital_renaissance_001 |
| 6 | Startup Fundamentals: From Idea to Launch | Lean startup methodology. Build business model canvas, customer interviews, MVP, pitch deck. Case studies from unicorns and failures. | $199 | startup_fundamentals_001 |
| 7 | Cybersecurity Fundamentals: Protect Yourself Online | Real threats — ransomware, phishing, identity theft, social engineering — and actionable defenses. Password security, encryption, 2FA. | $199 | cybersecurity_fundamentals_001 |

## Tier 3 — STEM & Social Science $189

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 8 | Data Structures and Algorithms | Master the fundamental building blocks of efficient software: arrays, trees, graphs, sorting, and searching. | $189 | cs_001 |
| 9 | Astrophysics: Black Holes, Dark Matter & the Cosmos | Big Bang to black holes, dark matter to gravitational waves. Einstein's relativity, quantum mechanics in space, search for life beyond Earth. | $189 | astrophysics_001 |
| 10 | Economics Fundamentals: Micro, Macro & Behavioral | Supply/demand, GDP, inflation, monetary policy, behavioral economics. Think like an economist. No math beyond basic algebra. | $189 | economics_fundamentals_001 |

## Tier 4 — Science & Philosophy $179

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 11 | Quantum Mechanics for Everyone | Demystifying quantum physics: understand the strange world of particles, waves, and probability. | $179 | sci_001 |
| 12 | Understanding Consciousness: From Neurons to AI | Neuroscience, philosophy, AI. Hard problem of consciousness, Chinese Room, can GPT be conscious? | $179 | consciousness_ai_001 |

## Tier 5 — History & Psychology $169

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 13 | Ancient Civilizations: Egypt, Greece, and Rome | Journey through the ancient world and discover the foundations of modern civilization. | $169 | hist_001 |
| 14 | Behavioral Psychology: From Pavlov to Kahneman | Classical conditioning to cognitive biases. Pavlov's dogs, Milgram, Stanford prison, modern behavioral economics. | $169 | behavioral_psych_001 |

## Tier 6 — History $159

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 15 | World War II: Turning Points and Legacy | Rise of fascism, major theaters (Europe/Pacific/Africa), Holocaust, atomic bomb, lasting impact on modern world. Primary sources + veteran testimonies. | $159 | wwii_history_001 |

## Tier 7 — Arts, Humanities & Practical Science $149

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 16 | Renaissance Art: Masters and Movements | Explore the artistic revolution of the Renaissance period, from Michelangelo to Da Vinci. | $149 | art_001 |
| 17 | Introduction to Machine Learning: From Theory to Practice | Linear regression to neural networks. 5 ML projects: spam classifier, image recognizer, recommendation system. Basic Python + high school math. | $149 | ml_intro_001 |
| 18 | Climate Science & Sustainability Solutions | Greenhouse gases, tipping points, feedback loops, renewable energy, carbon footprints, policy approaches. Facts vs. myths. | $149 | climate_science_001 |
| 19 | Creative Writing Workshop: Fiction & Memoir | Character development, plot, dialogue, prose. Weekly prompts, peer feedback, revision. Finish short stories or memoir chapters. | $149 | creative_writing_001 |

## Tier 8 — Literature & Film $139

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 20 | Shakespeare: Tragedies and Comedies | Deep dive into Shakespeare's greatest works, analyzing themes, language, and timeless human drama. | $139 | lit_001 |
| 21 | Modern American Literature: Hemingway to Morrison | Lost Generation, Beat Generation, Postmodernism. War, race, identity, the American Dream. | $139 | american_lit_001 |
| 22 | Film Analysis: Storytelling Through Cinema | Cinematography, editing, sound design, narrative. Hitchcock to Tarantino, Hollywood to world cinema. Visual language of film. | $139 | film_analysis_001 |

## Tier 9 — Philosophy & Music $129

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 23 | Ancient Philosophy: From Socrates to Seneca | 1,000 years of Western philosophy — Socratic dialogues, Stoic meditations. Apply ancient wisdom to stress, ethics, meaning. | $129 | ancient_philosophy_001 |
| 24 | Music Theory & Composition for Beginners | Notation, harmony, scales, chords, song structure, composition. Why certain chords sound happy; how rhythm creates groove. | $129 | music_theory_001 |

## Tier 10 — Wellness $99

| # | Title | Description | Price | course_id |
|---|---|---|---|---|
| 25 | Mindfulness & Meditation: Science-Based Stress Reduction | Ancient wisdom + modern neuroscience. Daily practice, anxiety, insomnia, difficult emotions. Just 10 minutes a day. | $99 | mindfulness_meditation_001 |

---

## How to send URLs back to the agent

As each Gumroad product is created, paste lines like:

```
ai_ml_001 : https://keywebster.gumroad.com/l/xxxxxx
python_data_science_001 : https://keywebster.gumroad.com/l/xxxxxx
```

The agent will batch-update Mongo's `courses` collection in a single atomic operation per drop.

## Total revenue potential

$279 + $249×2 + $199×4 + $189×3 + $179×2 + $169×2 + $159 + $149×4 + $139×3 + $129×2 + $99 = **$4,237** for one of each across the catalog.
