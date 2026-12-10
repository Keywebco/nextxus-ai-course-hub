# Scholar Course Audit — 2026-05-21

## Totals
- Total courses: 45
- Free (price=0): 16
- Paid (price>0): 29
- Wired to Gumroad: 4
- Missing from Gumroad: 25

## 4 Wired
| course_id | title | price | gumroad_url |
|---|---|---|---|
| collab_test_1775068288 | Self-Growing AI Systems | $459 | https://keywebster.gumroad.com/l/ihcht |
| test_collab_001 | Advanced Federation AI Systems | $399 | https://keywebster.gumroad.com/l/yjfuu |
| job_004 | Certified Data Analyst with Python & SQL | $349 | https://keywebster.gumroad.com/l/nlqsj |
| job_001 | Project Management Professional (PMP) Certification Prep | $299 | https://keywebster.gumroad.com/l/vjblsj |

## 25 Missing from Gumroad — Definitive [Title] - [Description] - [Price] List

(Full list in /app/memory/GUMROAD_LISTINGS_PLAINTEXT.txt)

## $5-Increment Compliance Finding

**0 of 29 paid courses compliant** — all prices end in $9 (legacy charm pricing).

### Proposed +$1 adjustment plan

| Current | Proposed | Count |
|---|---|---|
| $459 | $460 | 1 |
| $399 | $400 | 1 |
| $349 | $350 | 1 |
| $299 | $300 | 1 |
| $279 | $280 | 1 |
| $249 | $250 | 2 |
| $199 | $200 | 4 |
| $189 | $190 | 3 |
| $179 | $180 | 2 |
| $169 | $170 | 2 |
| $159 | $160 | 1 |
| $149 | $150 | 4 |
| $139 | $140 | 3 |
| $129 | $130 | 2 |
| $99 | $100 | 1 |

Net change: +$1 per course × 29 = +$29 catalog uplift ($5,367 → $5,396).

## Architect Decision Pending

Three possible readings of "$5 Increment Standard":

(a) Multiple of $5 — round each price up by $1
(b) Expose token math — same price update + add `tokens` field to each course (`tokens = price / 5`)
(c) Visual "$5 Increment" tier badge in listing copy

Awaiting Architect green-light before mutating prices in Mongo.
