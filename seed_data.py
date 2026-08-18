"""
Phase 1 seed dataset for UTK Research Finder.

RULE FOR THIS FILE: every faculty record must trace back to an official UTK
(or UTK-department) source URL, which is stored in `source_urls`. If you
can't find a real source for a field, leave it blank / 'unspecified' —
never guess. This is what separates a real product from a fabricated demo.

This is a starting set of 13 faculty pulled from official department pages,
spanning AI/ML, medical imaging, drug delivery, and nuclear/energy — chosen
because they cover the example interest areas in the founder's spec (AI,
cancer, medical imaging, biology, energy, nuclear engineering).

NEXT STEP (do this with a human, not by scraping blind): expand to 20 by
adding a few from Chemistry (drug discovery), EEB/Biology (cancer biology),
and Psychology/Neuroscience — see TODO at bottom of this file.
"""

import sqlite3
from datetime import date

TODAY = date.today().isoformat()

FACULTY = [
    {
        "name": "Jacqueline A. Johnson",
        "title": "Professor",
        "department": "Biomedical Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Develops magnetic nanoparticle tracers for magnetic particle imaging (MPI), "
            "an emerging imaging modality with potential applications in cancer cell "
            "detection, blood perfusion modeling, and implanted cell tracking."
        ),
        "research_tags": "medical imaging,cancer,nanoparticles,biomaterials,diagnostics",
        "faculty_url": "https://tickle.utk.edu/bme/faculty/jacqueline-johnson/",
        "lab_url": None,
        "publications_url": "https://tickle.utk.edu/bme/research/areas/medical-imaging-and-diagnostics/",
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://tickle.utk.edu/bme/research/areas/medical-imaging-and-diagnostics/",
    },
    {
        "name": "Colleen Crouch",
        "title": "Faculty",
        "department": "Biomedical Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Works on medical and biomedical imaging research within BME's imaging and "
            "diagnostics group."
        ),
        "research_tags": "medical imaging,diagnostics,biomedical engineering",
        "faculty_url": "https://tickle.utk.edu/bme/faculty/colleen-crouch/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://tickle.utk.edu/bme/research/areas/medical-imaging-and-diagnostics/",
    },
    {
        "name": "Hector Santos-Villalobos",
        "title": "Assistant Professor",
        "department": "Electrical Engineering and Computer Science",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Works on computational imaging and multi-modal AI systems: deep learning, "
            "computer vision, biometrics recognition, and explainable AI. Holds a joint "
            "appointment with Oak Ridge National Laboratory and has applied this work to "
            "healthcare and life-sciences imaging problems."
        ),
        "research_tags": "artificial intelligence,machine learning,computer vision,deep learning,medical imaging,biometrics",
        "faculty_url": "https://eecs.utk.edu/people/hector-santos-villalobos/",
        "lab_url": None,
        "publications_url": "https://scholar.google.com/citations?user=CWMDop4AAAAJ&hl=en",
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://eecs.utk.edu/faculty/,https://eecs.utk.edu/people/hector-santos-villalobos/",
    },
    {
        "name": "Catherine Schuman",
        "title": "Assistant Professor",
        "department": "Electrical Engineering and Computer Science",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Researches neuromorphic computing, spiking neural networks, and "
            "evolutionary/genetic algorithms — brain-inspired AI hardware and algorithms."
        ),
        "research_tags": "artificial intelligence,machine learning,neuromorphic computing,neuroscience,algorithms",
        "faculty_url": "https://eecs.utk.edu/faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://eecs.utk.edu/faculty/",
    },
    {
        "name": "Fnu Suya",
        "title": "Assistant Professor",
        "department": "Electrical Engineering and Computer Science",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Works on trustworthy machine learning, cybersecurity and privacy, and "
            "machine learning robustness."
        ),
        "research_tags": "artificial intelligence,machine learning,cybersecurity,privacy",
        "faculty_url": "https://eecs.utk.edu/faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://eecs.utk.edu/faculty/",
    },
    {
        "name": "Michela Taufer",
        "title": "Mathworks Professor",
        "department": "Electrical Engineering and Computer Science",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Leads work in high performance computing and big data analytics, including "
            "software systems that support large-scale scientific and AI workloads."
        ),
        "research_tags": "high performance computing,big data,machine learning,software systems",
        "faculty_url": "https://eecs.utk.edu/faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://eecs.utk.edu/faculty/",
    },
    {
        "name": "Hongkai Yu",
        "title": "Associate Professor",
        "department": "Electrical Engineering and Computer Science",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Founded the Cleveland Vision & AI Lab before joining UTK; works on computer "
            "vision, robotics, and machine learning, including AI-enabled autonomous "
            "vehicles and robot arms for agricultural and environmental monitoring."
        ),
        "research_tags": "artificial intelligence,machine learning,computer vision,robotics,sustainability,agriculture",
        "faculty_url": "https://eecs.utk.edu/eecs-welcomes-new-associate-professors/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://eecs.utk.edu/eecs-welcomes-new-associate-professors/",
    },
    {
        "name": "Belinda Akpa",
        "title": "Associate Professor",
        "department": "Chemical and Biomolecular Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Integrates predictive modeling and machine learning into the development of "
            "antigens and delivery platforms for viral and bacterial disease targets — "
            "computational drug/vaccine delivery design."
        ),
        "research_tags": "drug discovery,machine learning,biology,vaccine design,chemical engineering",
        "faculty_url": "https://engineer.utk.edu/artificial-enhancements/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://engineer.utk.edu/artificial-enhancements/",
    },
    {
        "name": "Jindong Tan",
        "title": "Professor",
        "department": "Biomedical Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Works on robotics for healthcare, including implantable surgical cameras "
            "that integrate AI to give surgeons multiple view angles and real-time "
            "feedback during procedures."
        ),
        "research_tags": "robotics,artificial intelligence,medical devices,biomedical engineering",
        "faculty_url": "https://engineer.utk.edu/artificial-enhancements/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://engineer.utk.edu/artificial-enhancements/",
    },
    {
        "name": "Jamie B. Coble",
        "title": "Professor, Associate Department Head, Southern Company Faculty Fellow",
        "department": "Nuclear Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Develops empirical modeling methods for monitoring nuclear energy production "
            "equipment, including anomaly detection, diagnostics, prognostics, risk "
            "assessment, and cybersecurity of reactor control systems."
        ),
        "research_tags": "nuclear engineering,energy,machine learning,cybersecurity,anomaly detection",
        "faculty_url": "https://ne.utk.edu/faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://tickle.utk.edu/research/strengths/energy/",
    },
    {
        "name": "Steven Skutnik",
        "title": "Faculty",
        "department": "Nuclear Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Researches sustainable nuclear fuel cycles, radioactive waste management, "
            "and novel safeguards techniques for advanced fuel cycle facilities."
        ),
        "research_tags": "nuclear engineering,energy,sustainability,waste management",
        "faculty_url": "https://ne.utk.edu/research/faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://ne.utk.edu/research/faculty/",
    },
    {
        "name": "Jason P. Hayward",
        "title": "Professor, UCOR Fellow",
        "department": "Nuclear Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Focuses on radiation instrumentation, especially for nonproliferation "
            "technologies and radiation imaging. Holds a joint appointment with Oak Ridge "
            "National Laboratory and the UT-ORNL Bredesen Center."
        ),
        "research_tags": "nuclear engineering,imaging,energy,instrumentation",
        "faculty_url": "https://ne.utk.edu/faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://ne.utk.edu/research/faculty/",
    },
    {
        "name": "Andrei Gribok",
        "title": "Research Associate Professor",
        "department": "Nuclear Engineering",
        "college": "Tickle College of Engineering",
        "research_summary": (
            "Research interests include artificial intelligence techniques applied to "
            "surveillance and diagnosis, plus inverse and ill-posed problems and "
            "regularization theory."
        ),
        "research_tags": "artificial intelligence,nuclear engineering,machine learning,diagnostics",
        "faculty_url": "https://ne.utk.edu/research-faculty/",
        "lab_url": None,
        "publications_url": None,
        "accepts_undergrads": "unspecified",
        "undergrad_info_url": None,
        "undergrad_info_note": None,
        "source_urls": "https://ne.utk.edu/research-faculty/",
    },
]


def seed(db_path="faculty.db"):
    conn = sqlite3.connect(db_path)
    with open("schema.sql") as f:
        conn.executescript(f.read())

    conn.execute("DELETE FROM faculty")  # idempotent re-seeding for Phase 1

    for f in FACULTY:
        conn.execute(
            """
            INSERT INTO faculty (
                name, title, department, college,
                research_summary, research_tags,
                faculty_url, lab_url, publications_url,
                accepts_undergrads, undergrad_info_url, undergrad_info_note,
                source_urls, last_verified
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                f["name"], f["title"], f["department"], f["college"],
                f["research_summary"], f["research_tags"],
                f["faculty_url"], f["lab_url"], f["publications_url"],
                f["accepts_undergrads"], f["undergrad_info_url"], f["undergrad_info_note"],
                f["source_urls"], TODAY,
            ),
        )

    conn.commit()
    print(f"Seeded {len(FACULTY)} faculty records into {db_path}")
    conn.close()


if __name__ == "__main__":
    seed()

# TODO (next data-collection session):
# - Add ~7 more faculty to reach 20, prioritizing gaps in this seed set:
#   * Chemistry — drug discovery (check chem.utk.edu faculty research pages)
#   * EEB / Biology — cancer biology, molecular biology (eeb.utk.edu, biology.utk.edu)
#   * Psychology & Neuroscience (psychology.utk.edu faculty research pages)
#   * UTHSC-affiliated cancer/biomedical researchers (uthsc.edu, for the AACMSP-style
#     UTK-UTHSC pipeline mentioned on studentsuccess.utk.edu/urf/listings/)
# - For each: confirm accepts_undergrads by actually checking the dept's undergrad
#   research page (e.g. does it list this person, or point to a program like HERO
#   or PSYC 489), don't guess.
