"""
UTK Research Finder — Phase 1 MVP

Student types free-text interests -> we extract keywords -> match against
faculty.research_tags -> show ranked results with an honest, explainable
match score.

Matching approach (deliberately simple for Phase 1 — semantic/embedding
matching is Phase 3): we compare the student's free text against each
faculty member's comma-separated tags using substring/word overlap, and
also check the plain-English research_summary as a fallback so a phrase
like "finding tumors" can still catch a tag like "cancer" if it's discussed
in the summary. This is NOT true semantic matching — it will miss
paraphrases like "spotting cancer early" vs "diagnostics" and will
sometimes need Phase 3 to fix. That's expected and fine for a proof of
concept.
"""

import os
import re
import sqlite3
import streamlit as st

DB_PATH = "faculty.db"


def ensure_db_exists():
    """Build faculty.db from seed_data.py on first run if it isn't there yet.
    This matters for deployment: faculty.db is gitignored on purpose (it's a
    generated artifact, not source data), so a freshly-deployed server won't
    have one until this runs once."""
    if not os.path.exists(DB_PATH):
        import seed_data
        seed_data.seed(DB_PATH)


def get_connection():
    ensure_db_exists()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def extract_keywords(text: str):
    """Very simple keyword extraction: lowercase, strip punctuation, drop
    common stopwords. Good enough for Phase 1; swap for NLP/LLM extraction
    in Phase 4 ("I don't know what I'm interested in" flow)."""
    stopwords = {
        "i", "im", "me", "my", "a", "an", "the", "and", "or", "but", "in",
        "on", "at", "to", "for", "of", "with", "about", "interested",
        "interest", "interests", "not", "sure", "what", "field", "want",
        "pursue", "really", "know", "am", "is", "are", "like", "into",
        "research", "specific", "exactly",
    }
    # Keep short-but-meaningful abbreviations that the length filter would
    # otherwise drop (this bit us in testing: "AI" was silently discarded).
    keep_short = {"ai", "ml", "cs", "ee"}
    words = re.findall(r"[a-z]+", text.lower())
    return [w for w in words if w not in stopwords and (len(w) > 2 or w in keep_short)]


def _word_match(keyword: str, phrase: str) -> bool:
    """True if `keyword` appears in `phrase` as a whole word (not just a
    substring). Prevents false positives like 'ai' matching inside
    'sustainability'. Short keywords (<=3 chars, e.g. 'ai', 'ml') always use
    word-boundary matching; longer keywords also allow substring containment
    so e.g. 'neuro' still matches 'neuroscience'."""
    if re.search(rf"\b{re.escape(keyword)}\b", phrase):
        return True
    if len(keyword) > 3 and keyword in phrase:
        return True
    return False


def score_faculty(row, keywords):
    tags = [t.strip().lower() for t in row["research_tags"].split(",")]
    summary = (row["research_summary"] or "").lower()

    matched_tags = set()
    for kw in keywords:
        for tag in tags:
            if _word_match(kw, tag) or _word_match(tag, kw):
                matched_tags.add(tag)
        if _word_match(kw, summary):
            for tag in tags:
                if _word_match(kw, tag):
                    matched_tags.add(tag)

    if not keywords:
        return 0, matched_tags

    # Score = how much of the STUDENT'S input is covered by this faculty
    # member's tags. This intentionally does not hide low-confidence matches
    # behind a fake high percentage.
    score = round(100 * len(matched_tags) / max(len(set(tags)), 1))
    # blend in coverage of the student's own keyword list so a single lucky
    # tag hit on a long faculty tag list doesn't look artificially strong
    coverage = len(matched_tags) / len(set(tags)) if tags else 0
    input_hit_words = sum(1 for kw in keywords if any(_word_match(kw, t) for t in tags))
    input_coverage = input_hit_words / len(keywords)
    final_score = round(100 * (0.5 * coverage + 0.5 * input_coverage))
    return final_score, matched_tags


def render_result(row, score, matched_tags):
    st.markdown(f"### {row['name']} — {row['department']}")
    st.markdown(f"**Research relevance: {score}%**")
    if matched_tags:
        st.markdown("**Matched research areas:** " + ", ".join(sorted(matched_tags)))
    st.markdown(f"**Why this faculty member matches:** Your interests overlap with "
                f"{len(matched_tags)} of their listed research area(s).")
    st.markdown(f"{row['research_summary']}")

    links = []
    if row["faculty_url"]:
        links.append(f"[Faculty page]({row['faculty_url']})")
    if row["lab_url"]:
        links.append(f"[Lab page]({row['lab_url']})")
    if row["publications_url"]:
        links.append(f"[Publications]({row['publications_url']})")
    if links:
        st.markdown(" · ".join(links))

    if row["accepts_undergrads"] == "confirmed_yes":
        st.success(f"Accepts undergraduate researchers. {row['undergrad_info_note'] or ''}")
    elif row["accepts_undergrads"] == "confirmed_no":
        st.warning(f"Not currently listed as accepting undergrads. {row['undergrad_info_note'] or ''}")
    else:
        st.info("Undergraduate research status not confirmed yet — reach out directly or "
                "check the department's undergraduate research page.")

    with st.expander("Source / last verified"):
        st.write(row["source_urls"])
        st.write(f"Last verified: {row['last_verified']}")

    st.divider()


def main():
    st.set_page_config(page_title="UTK Research Finder", page_icon="🔎", layout="centered")
    st.title("🔎 UTK Research Finder")
    st.caption(
        "Find UTK faculty whose research matches your interests. "
        "Phase 1 proof of concept — 13 real, source-verified faculty profiles."
    )

    example = "I'm interested in AI, cancer, medical imaging, and biology, but I'm not sure exactly what field I want to pursue."
    student_input = st.text_area("Describe what you're interested in:", placeholder=example, height=100)

    if st.button("Find matching faculty", type="primary") and student_input.strip():
        keywords = extract_keywords(student_input)
        conn = get_connection()
        rows = conn.execute("SELECT * FROM faculty").fetchall()
        conn.close()

        results = []
        for row in rows:
            score, matched_tags = score_faculty(row, keywords)
            if score > 0:
                results.append((score, row, matched_tags))

        results.sort(key=lambda x: x[0], reverse=True)

        if not results:
            st.warning(
                "No matches in the current 13-faculty starter dataset. Try broader terms "
                "(e.g. 'machine learning' instead of 'convolutional neural networks') — "
                "or this is a sign we need to expand the database toward your topic."
            )
        else:
            st.subheader(f"{len(results)} matching faculty found")
            for score, row, matched_tags in results:
                render_result(row, score, matched_tags)

    with st.expander("Browse all faculty in the database"):
        conn = get_connection()
        rows = conn.execute("SELECT name, department, research_tags FROM faculty ORDER BY department").fetchall()
        conn.close()
        for row in rows:
            st.markdown(f"- **{row['name']}** ({row['department']}) — {row['research_tags']}")


if __name__ == "__main__":
    main()
