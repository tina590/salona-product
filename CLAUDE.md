# Salona — project instructions

Salona (صالونا) is a Saudi women's beauty booking app. This repository is the product knowledge base. It holds no application code yet.

## Sources of truth, in order
1. The original product board (20 functional modules). Status: **not yet imported**. See `docs/00_Project_Governance/Source_Inventory.md`.
2. Module 00, the Salona Product Design Constitution (10 chapters, approved). See `docs/03_Design_System/`.
3. Registries REG-01 to REG-06 that are built from Module 00. REG-01 Colour v1.1.0 is approved, and the rest are pending owner approval.

## Rules
- Do not build application screens, redesign the product or rewrite approved functionality.
- Keep every original ID exactly as written in the source: modules, requirements, rules, decisions, screens, scenarios and journeys. Do not renumber them.
- Do not invent content. Anything missing is marked `Pending clarification`, and any source that can't be retrieved is marked `Unavailable`.
- Every rule, decision and screen must cite its source module or chapter and its decision ID.
- When decisions conflict, log the conflict in `docs/00_Project_Governance/` and do not resolve it silently. The latest explicitly approved decision wins, subject to higher-level requirements.
- Originals go in `docs/08_Source_Archive/` unchanged. Summaries never replace them.
- Do not create empty placeholder files.
- Ask Tina before changing app code, pushing to main, or making any change that can't be undone.

## Layout
| Folder | Holds |
|---|---|
| docs/00_Project_Governance | Source inventory, decision register, conflict log, changelog |
| docs/01_Product_Strategy | Problem, market, business model (from approved sources only) |
| docs/02_Functional_Blueprint | Master Module Index, business rules, `modules/<original ID>/` |
| docs/03_Design_System | Module 00 constitution and REG-01 to REG-06 |
| docs/04_Customer_Journeys | Journeys, original flow diagrams, derived Mermaid diagrams |
| docs/05_Screen_Specifications | Master Screen Register and per-screen specifications |
| docs/06_Technical_Architecture | Stack, APIs, data model (from approved sources only) |
| docs/07_Quality_and_Testing | Test register, acceptance criteria, release gates |
| docs/08_Source_Archive | Unmodified original exports |

App code, assets and tests will go in their own framework folders once a stack is chosen.
