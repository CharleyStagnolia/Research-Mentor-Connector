-- UTK Research Finder — Phase 1 schema
-- Deliberately simple: one table. Normalize later once we have real usage data
-- telling us what actually needs to be split out (e.g. a separate publications
-- table, a separate labs table).

CREATE TABLE IF NOT EXISTS faculty (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,

    -- Identity
    name                TEXT NOT NULL,
    title               TEXT,               -- e.g. "Assistant Professor"
    department          TEXT NOT NULL,       -- e.g. "Biomedical Engineering"
    college             TEXT,                -- e.g. "Tickle College of Engineering"

    -- What they work on
    research_summary    TEXT,                -- 1-3 plain-English sentences
    research_tags       TEXT NOT NULL,       -- comma-separated lowercase keywords
                                              -- used for matching, e.g.
                                              -- "medical imaging,machine learning,cancer"

    -- Links (never fabricated — null if we don't have a real one)
    faculty_url         TEXT,                -- official UTK/dept profile page
    lab_url             TEXT,
    publications_url    TEXT,                -- Google Scholar / dept publications page

    -- Undergrad research status — honesty over completeness.
    -- Values: 'confirmed_yes', 'confirmed_no', 'unspecified'
    accepts_undergrads      TEXT DEFAULT 'unspecified',
    undergrad_info_url      TEXT,
    undergrad_info_note     TEXT,            -- short quote/paraphrase of what the
                                              -- dept page actually says, if anything

    -- Provenance — required for every row. This is what makes the difference
    -- between a real product and a fabricated one.
    source_urls         TEXT NOT NULL,       -- comma-separated URLs data was pulled from
    last_verified        TEXT NOT NULL       -- ISO date we checked the source
);

CREATE INDEX IF NOT EXISTS idx_department ON faculty(department);
