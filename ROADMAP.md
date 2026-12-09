# ResearchScope — Roadmap

Last reviewed: 9 Dec 2026. Ticked items are in the code on `main`. Open items in v0.3 are the best
place to start contributing; see [CONTRIBUTING.md](CONTRIBUTING.md) and the
[code of conduct](CODE_OF_CONDUCT.md).

## Shipped since the MVP (Apr–Jul 2026)

- [x] More data sources: OpenAlex, Semantic Scholar (bulk A* coverage: AAAI, IJCAI, CHI, SIGIR, WWW, KDD, WSDM, SIGMOD, ICSE), PMLR, CVF Open Access (CVPR, ICCV, ECCV) and the NeurIPS/ICML/ICLR virtual-site listings
- [x] 20 Q1 journals tracked (JMLR, TMLR, TACL, TPAMI, IJCV and others)
- [x] FastAPI backend on Railway: PostgreSQL full-text search, JWT accounts, favourites and notes (`backend/`)
- [x] Conference recommender (TF-IDF venue matching) and journal recommender
- [x] Hugging Face dataset `kishormorol/researchscope-papers`, pushed after every pipeline run (paper records and instruction-tuning pairs)
- [x] Full-text section dataset from A* papers via GROBID (`src/fulltext/`)
- [x] CiteLens integration for citation analysis of any arXiv paper
- [x] Three-theme interface


## v0.1 — MVP (Apr 2026, done)

**Data sources:**
- [x] arXiv preprints (via `arxiv` package + Atom API fallback)
- [x] ACL Anthology (search API + venue JSON fallback)

**Intelligence pipeline:**
- [x] Normalised Paper/Author/Lab/University schema
- [x] Near-duplicate detection (Jaccard title similarity)
- [x] Keyword-based topic tagging (25+ topics)
- [x] Paper type detection (survey, benchmark, dataset, methods, …)
- [x] L1–L4 difficulty classification with plain-English reason
- [x] 4-score system: paper_score, read_first_score, content_potential, momentum
- [x] Score breakdowns + transparent reasoning
- [x] Author aggregation with momentum scoring
- [x] Lab / industry aggregation
- [x] University aggregation
- [x] 3-layer research gap engine (explicit, pattern, starter)
- [x] Creator content generation (tweet, LinkedIn, newsletter, video script)
- [x] Daily editorial queue

**Frontend:**
- [x] Homepage with stats, top papers, editorial digest
- [x] Papers page (filterable, sortable, score breakdown)
- [x] Topics page (reading paths, starter/frontier packs)
- [x] Research Gaps page (3 gap types, starter ideas)
- [x] Authors page (momentum, topics, profile)
- [x] Labs & Universities page (output, momentum)
- [x] Conferences page
- [x] Dark mode

**Infrastructure:**
- [x] GitHub Actions daily pipeline
- [x] GitHub Pages static deployment
- [x] Config-driven weights and venues

---

## v0.2 — Conference Expansion

- [x] **OpenReview connector** — ICLR, NeurIPS, ICML, COLM with oral/spotlight/poster acceptance-tier signals (feeds `quality_hint`; oral/spotlight surfaced as paper badges)
- [x] **PMLR connector** — ICML proceedings (`src/connectors/pmlr_connector.py`)
- [x] **CVF connector** — CVPR, ICCV, ECCV (`src/connectors/cvf_connector.py`)
- [x] **Conference virtual-site connector** — NeurIPS, ICML, ICLR accepted-paper listings, used because the OpenReview API now blocks anonymous CI requests (`src/connectors/miniconf_connector.py`)
- [ ] Per-conference explorer pages with theme detection
- [ ] Best paper award tracking
- [ ] Acceptance rate context per venue
- [ ] Conference comparison view

---

## v0.3 — Semantic Intelligence

- [ ] **Sentence-transformer embeddings** for semantic dedup and clustering
  - Replace Jaccard with cosine similarity
  - Better topic clustering beyond keywords
- [ ] **Citation network** via Semantic Scholar API
  - Real citation counts
  - Influential citations
  - Paper ancestry / descendant graphs
- [ ] **Paper lifecycle tracking**
  - Link arXiv preprint → accepted conference version
  - "First seen / accepted at" timeline
  - Maturity stage auto-classification

---

## v0.4 — LLM Enrichment (optional)

- [x] Full-text PDF parsing via GROBID, split into sections (`src/fulltext/`)
- [x] Chat with a paper: cited, streamed answers in the API (`backend/app/routers/chat.py`); switched off on the live API until a model provider is configured

- [ ] Optional LLM-powered enrichment stage (requires API key)
  - Better summaries from full PDF text
  - Richer "why it matters" explanations
  - Automatic limitations extraction from PDFs
- [ ] Preserve rule-based fallback when no API key is set

---

## v0.5 — Learning System

- [ ] Curated reading paths per topic (hand-edited + auto-generated)
- [ ] Prerequisites graph visualisation
- [ ] "Start here" vs "Go deeper" track separation
- [ ] Paper difficulty quiz / self-assessment
- [ ] User reading history (localStorage)

---

## v0.6 — Creator Tools

- [ ] Creator dashboard — per-paper content package download
- [ ] Email newsletter template export
- [ ] Slides outline generator
- [ ] "Explain to non-expert" generator

---

## v0.7 — Community & Personalisation

- [ ] Topic subscriptions (RSS feed per topic)
- [ ] Custom watchlists (stored in localStorage)
- [ ] "Papers like this one" recommendations
- [ ] Author follow + alert

---

## Conference Connectors

| Conference | Area | Status |
|---|---|---|
| ICLR | ML | Done (OpenReview, virtual site) |
| NeurIPS | ML | Done (OpenReview, virtual site) |
| ICML | ML | Done (OpenReview, PMLR, virtual site) |
| COLM | LM | Done (OpenReview) |
| CVPR | CV | Done (CVF) |
| ICCV | CV | Done (CVF) |
| ECCV | CV | Done (CVF) |
| CHI | HCI | Done (Semantic Scholar bulk) |
| SIGIR | IR | Done (Semantic Scholar bulk) |
| AAAI | AI | Done (Semantic Scholar bulk) |
| IJCAI | AI | Done (Semantic Scholar bulk) |
| WWW | Web | Done (Semantic Scholar bulk) |

---

## Known Limitations

- Affiliation extraction is heuristic (keyword matching) — no ground-truth author-institution database
- Deduplication matches arXiv IDs first, then title Jaccard similarity — may miss paraphrased titles (embeddings planned for v0.3)
- All tagging and difficulty are rule-based — LLM enrichment planned for v0.4
- ACL search API availability is not guaranteed — falls back gracefully to empty
- No persistent state between pipeline runs (each run is a full refresh)
