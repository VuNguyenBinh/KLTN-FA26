---
name: paper-no-ai
description: |
  Use when writing, drafting, editing, or reviewing an academic paper, thesis,
  manuscript, abstract, or its reference list. Two jobs: (1) prevent the substantive
  errors AI makes in papers (fabricated/mis-cited references, invalid DOIs, tortured
  phrases, fluent-but-unsound claims); (2) remove the stylistic tells that make a
  paper read as AI-written (overused vocabulary, not-X-but-Y, rule-of-three, em
  dashes, bold-label bullets, inflated significance, leftover chatbot text, markdown
  artifacts). Trigger on "write the paper", "references", "citations", "does this
  sound AI", "academic writing", or before submitting a manuscript.
---

# paper_no_AI — write papers that are correct and don't read as AI

Two independent failures sink an AI-assisted paper: **wrong facts** (a reviewer verifies one citation, finds it invented, and distrusts everything) and **obvious AI tells** (the prose pattern-matches to ChatGPT, so a committee doubts the work is the author's). This skill handles both. It composes with `writing-clearly-and-concisely` (what good prose does) and `humanizer` (removing AI tells from any text); load those for a deeper rewrite.

The single most reliable principle, stated once: **no claim and no citation ships until it is checked against the real source.** A detector score proves nothing; a verified reference proves everything.

---

## Part A — Substantive errors to prevent

### A1. Fabricated references (the most-documented AI error)
AI invents sources that do not exist, often by mixing real fragments: a real author paired with a title they never wrote, or a real journal credited with a study it never published. Reported fabrication rates run from ~18% (GPT-4) to ~55% (GPT-3.5), and the share of papers with at least one fabricated reference rose more than 12x from 2023 to 2025.

**Prevent:** never let the model generate the reference list from memory. Pull every citation from a real database (the publisher page, arXiv, IEEE Xplore, PubMed, a DOI resolver). Use AI only for prose, never to mint a citation.

### A2. Metadata errors in real references
Even a real source gets wrong details: invented DOIs, wrong year, wrong page numbers. One study found ~45% of the *real* citations still had an error; among fabricated citations with a DOI, ~64% linked to a real but unrelated paper. A live DOI link is not proof the citation is right.

**Prevent:** click every DOI and confirm it resolves to the paper you cited. Validate ISBN checksums. Check author list, year, venue, and page range against the source itself, not against what the model wrote.

### A3. Tortured phrases / wrong terminology
Paraphrase-to-evade or weak generation produces grammatical but technically wrong terms: "formic corrosive" for formic acid, "signal-to-commotion" for signal-to-noise. Publishers screen for these before review.

**Prevent:** keep standard field terms exact. If a phrase for a known concept looks unusual, replace it with the canonical term. Do not let a rewrite swap domain vocabulary for synonyms.

### A4. Fluent but unsound content
AI writes text that reads convincingly while the argument has no basis — numbers with no source, a method step that does not follow, a conclusion the data does not support. This passes a casual read and fails a careful one.

**Prevent:** every quantitative claim traces to a named source or to your own results file. Every method claim matches what the code/experiment actually did. State a limitation rather than smoothing over a gap.

---

## Part B — AI tells to remove

A tell is weak alone and strong in clusters. Fix the pattern, not just the flagged word.

### B1. Overused vocabulary (cut or replace)
These words spiked in papers after ChatGPT and are overrepresented in its output. One or two is coincidence; several in a paragraph is the signal.
`delve, intricate/intricacies, meticulous, pivotal, crucial, vital, realm, landscape (abstract), underscore, highlight (verb), showcase, leverage, robust (figurative), tapestry, testament, enduring, boasts, bolster, garner, interplay, vibrant, foster, align with, seamless, groundbreaking, nuanced, multifaceted`.
Say what the thing actually is instead.

### B2. Structural patterns
- **not-X-but-Y:** "not just X, it's Y"; "X rather than Y"; "no A, no B, just C". State the point directly; keep a contrast only if the negative half corrects a real belief.
- **Rule of three:** triads of adjectives or clauses used to sound complete. Keep three only when three distinct ideas exist.
- **-ing tail clauses:** sentences ending in "…, highlighting its importance / ensuring reliability / reflecting a broader trend". Cut or turn into a plain claim.
- **Inflated significance:** "stands as a testament", "marks a pivotal moment", "plays a key role", "setting the stage for", "leaves an indelible mark", "reflects a broader". End on the concrete fact.
- **Stock section templates:** "Despite these challenges…", a "Challenges and Future Outlook" section, a closing "In summary / Overall" that restates the verdict.
- **Avoiding basic verbs:** "serves as / functions as / boasts / features" where "is / has" is correct.
- **Vague association:** "associated with", "in connection with", "linked to", "widely associated with" used to imply a relationship without stating it — Wikipedia lists this among the most common signs. Name the actual relationship.
- **Vague attribution / overgeneralized opinion:** "Experts argue", "Some critics argue", "Observers have noted", "several studies suggest" while citing few sources or none. Attribute to the specific source, or drop the claim.
- **Emphasis on coverage/notability:** "featured/profiled in", "independent coverage", "maintains a strong digital presence". In a paper this reads as padding; state the finding, not who mentioned it.

### B3. Formatting and markup artifacts (the hardest tells to deny)
- Title Case in headings instead of sentence case; bold applied to every list label; emoji in headings; curly quotation marks and apostrophes left from a chatbot paste.
- Markdown leaking into the document: `**bold**`, `#` headings, `---` dividers, `[text](url)` links, and triple-backtick fences — the most unambiguous sign.
- Exposed model artifacts: strings like `contentReference[oaicite:1]`, `utm_source=openai`/`chatgpt.com`, placeholders like `INSERT_SOURCE_URL`, `PASTE_YOUTUBE_VIDEO_URL_HERE`, dates like `2025-XX-XX`.
- Em dashes used where a comma, colon, or period belongs (match the venue/author style; in this project, avoid them).

### B4. Leftover chatbot text
Search and delete before every submission: "as an AI language model", "as of my last knowledge update", "I hope this helps", "Certainly!", "Would you like…", "Let me know", "Here is a …-style article", HTML comments like `<!-- Delete before submission -->`, and any abrupt mid-sentence cut-off.

Also cut hedging disclaimers about source availability — a chatbot tell when it cannot find material: "based on available information", "while specific details are limited/scarce", "not widely documented/disclosed", "in the provided sources", "should not be confused with". A real paper states what it knows and cites it, or omits the claim.

---

## Part C — Pre-submission checklist

Run this before handing a paper to anyone:

1. **References:** every entry pulled from a real database; every DOI clicked and confirmed to resolve to that exact paper; author/year/venue/pages verified; no dead or home-page-only links; ISBN checksums valid.
2. **Claims:** every number traces to a source or a results file; every method sentence matches the actual experiment.
3. **Terminology:** domain terms are canonical, no tortured phrases.
4. **Vocabulary sweep:** search the B1 list; thin out clusters.
5. **Structure sweep:** search for "not just", " rather than", "stands as", "plays a key role", "highlighting", "ensuring", "Despite these"; rewrite hits.
6. **Markup sweep:** no stray `**`, `#`, triple backticks, `---`, markdown links, `utm_source=`, `XX-XX` dates, or placeholder tokens.
7. **Leftover sweep:** search "as an AI", "I hope this", "Would you like", "knowledge update".
8. **Read aloud:** if a section sounds like a brochure or every paragraph has the same shape, rewrite the paragraph around its one real point.

---

## Caveats (do not overcorrect)

- **Detectors are unreliable.** GPTZero/Pangram have non-trivial error rates and are defeated by light paraphrasing; a high score is not evidence and a low score is not clearance. Do not chase a detector number.
- **No single sign proves AI authorship.** Humans use dashes, triads, and the word "delve"; after 2022 they use it more. Fix clusters, keep natural prose.
- **People read AI text at about chance level.** A 2025 study found humans no better than chance at telling LLM text from human text, and date alone can clear a text (nothing before 30 Nov 2022 is AI-written). This is why the source check, not a gut read, is the test that holds up.
- **The reliable check is the source, not the style.** The one test that actually separates AI slop from real work is whether the sources support the text. Prioritize Part A and the Part C reference check over cosmetic style edits.
- **Avoid producing robotic prose** by stripping all rhythm. The goal is writing that reads as the author's, not writing that reads as nothing.

---

## Sources

- Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup): https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- *Confabulated references in the age of AI* (Exploration Publishing): https://www.explorationpub.com/Journals/em/Article/1001385
- *GhostCite: citation validity in the age of LLMs* (arXiv): https://arxiv.org/pdf/2602.06718
- *Detection of tortured phrases in scientific literature* (arXiv): https://arxiv.org/pdf/2402.03370
- *BadScientist: convincing but unsound papers* (arXiv): https://arxiv.org/pdf/2510.18003
- *Surge in AI-associated words in academic writing* (medRxiv): https://www.medrxiv.org/content/10.1101/2024.05.31.24308296.full.pdf
- *How AI-generated prose diverges from human writing* (Reuters Institute): https://reutersinstitute.politics.ox.ac.uk/news/how-ai-generated-prose-diverges-human-writing-and-why-it-matters

Figures differ across studies and some secondary sources are blogs; open the original paper before quoting a specific number.
