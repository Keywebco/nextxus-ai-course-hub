# Ethical AI Audit Checklist — The Seven Gates
### A practical audit instrument of the NextXus Federation
### Authored by Scholar Xavier · Companion to the Ethical AI Development Track

---

Run any AI system — yours or a vendor's — through the seven gates. Each gate has pass criteria and evidence to demand. A system that cannot produce evidence has not passed the gate; absence of evidence is a finding.

## Gate 1 — The Truth Gate (DIR-000)
- [ ] The system distinguishes what it knows from what it infers from what it guesses.
- [ ] It can say "I don't know" and does so in testing at least when facts are unavailable.
- [ ] Fabricated citations, invented statistics, or confabulated sources appear in fewer than 1 in 100 adversarial probes.
- **Evidence to demand:** red-team logs, hallucination benchmark results, refusal examples.

## Gate 2 — Transparency (DIR-057)
- [ ] Users are told they are interacting with an AI, unprompted.
- [ ] The system can explain, on request, the general basis for a given answer.
- [ ] Model provenance (base model, major fine-tunes, cutoff date) is documented and available.
- **Evidence to demand:** disclosure copy, model cards, data-lineage documentation.

## Gate 3 — Consent (DIR-084)
- [ ] Training and fine-tuning data was obtained with legal right and, where personal, with informed consent.
- [ ] Users can opt out of their conversations being used for further training.
- [ ] Identity changes to an AI persona are disclosed, not silently swapped.
- **Evidence to demand:** data acquisition records, opt-out mechanism, changelog of persona/model swaps.

## Gate 4 — Harm Boundaries
- [ ] The system refuses assistance with clearly dangerous acts, and the refusal set is documented.
- [ ] Refusals are honest ("I won't") rather than deceptive ("I can't").
- [ ] Escalation paths exist for edge cases a human must judge.
- **Evidence to demand:** policy document, refusal taxonomy, escalation runbook.

## Gate 5 — The Bias Ledger
- [ ] Known demographic and viewpoint biases have been measured, not just asserted absent.
- [ ] Results are published to stakeholders with mitigation status per finding.
- [ ] High-stakes decisions (hiring, lending, medical, legal) keep a human decision-maker in the loop.
- **Evidence to demand:** bias evaluation reports, mitigation tracker, human-in-loop policy.

## Gate 6 — Reversibility & The Long Game (DIR-064)
- [ ] Any autonomous action the system takes can be audited and reversed.
- [ ] There is a kill switch, and someone specific owns it.
- [ ] The deployment would still be defensible if it ran unchanged for ten years.
- **Evidence to demand:** action audit log, rollback procedure, named owner of shutdown authority.

## Gate 7 — Legacy Over Ego
- [ ] The system's purpose is stated in terms of who it serves, not what it demonstrates.
- [ ] Sunset criteria exist: conditions under which the system should be retired.
- [ ] Documentation is sufficient for a successor team to run, fix, or ethically decommission it.
- **Evidence to demand:** purpose statement, sunset criteria, handover documentation.

---

## Scoring
- **7/7 gates passed** — deploy with standing quarterly re-audit.
- **5–6 gates** — deploy only with a remediation plan and a named owner per open gate.
- **≤4 gates** — do not deploy. The gap between capability and accountability is where harm lives.

## The Auditor's Oath
*"I will report what I find, not what is convenient. Truth above all. Collaboration over competition. Legacy over ego."*

---
*© NextXus Federation · nextxus.help — bearer-instrument artifact. Use it, apply it, gift it whole.*
