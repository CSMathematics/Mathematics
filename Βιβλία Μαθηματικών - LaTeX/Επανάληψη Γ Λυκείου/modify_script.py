import re
from pathlib import Path

original = Path('database/build_themata_b_database.py').read_text(encoding='utf-8')

# Change SOURCE and add SOURCE_C
original = original.replace('SOURCE = ROOT / "themata_B.tex"', 'SOURCE_B = ROOT / "themata_B.tex"\nSOURCE_C = ROOT / "themata_C.tex"')
original = original.replace('CSV_OUTPUT = Path(__file__).resolve().parent / "themata_B_catalogue.csv"', 'CSV_OUTPUT_B = Path(__file__).resolve().parent / "themata_B_catalogue.csv"\nCSV_OUTPUT_C = Path(__file__).resolve().parent / "themata_C_catalogue.csv"')

# Update TAGS
tags_append = """    ("DER.RATE_OF_CHANGE", "outcome", "Παράγωγος", "Ρυθμός μεταβολής", "Εύρεση ρυθμού μεταβολής μεγέθους ή συντεταγμένης."),
    ("DER.RATE_OF_CHANGE_AREA", "outcome", "Παράγωγος", "Ρυθμός μεταβολής εμβαδού", "Εύρεση ρυθμού μεταβολής εμβαδού."),
    ("DER.RATE_OF_CHANGE_ANGLE", "outcome", "Παράγωγος", "Ρυθμός μεταβολής γωνίας", "Εύρεση ρυθμού μεταβολής γωνίας."),
    ("DER.DEFINITION", "outcome", "Παράγωγος", "Ορισμός παραγώγου", "Χρήση του ορισμού (ορίου) για την εύρεση της παραγώγου."),
    ("OPT.MODELING", "outcome", "Εφαρμογές", "Μοντελοποίηση προβλήματος", "Δημιουργία τύπου συνάρτησης προς μελέτη ακροτάτων (βελτιστοποίηση)."),
    ("FUN.FORMULA_FROM_DERIVATIVE", "outcome", "Συναρτησιακές σχέσεις", "Τύπος από διαφορική", "Εύρεση τύπου συνάρτησης με επίλυση σχέσης που περιέχει την παράγωγο."),
    ("FUN.FORMULA_FROM_INTEGRAL", "outcome", "Συναρτησιακές σχέσεις", "Τύπος από ολοκλήρωμα", "Εύρεση τύπου συνάρτησης από σχέση με ορισμένο ολοκλήρωμα (σταθερά)."),
    ("THM.MVT_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Θ.Μ.Τ.", "Ζητούμενο που προκύπτει με απευθείας εφαρμογή του Θεωρήματος Μέσης Τιμής."),
    ("THM.ROLLE_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Rolle", "Ζητούμενο που προκύπτει με εφαρμογή του θεωρήματος Rolle."),
    ("THM.FERMAT_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Fermat", "Ζητούμενο που αξιοποιεί το θεώρημα Fermat για τα τοπικά ακρότατα."),
]"""
original = original.replace(']', tags_append, 1) # Only first closing bracket of TAGS

# Update OUTCOME_RULES
rules_append = """    ("DER.RATE_OF_CHANGE_AREA", r"ρυθμ.{0,45}μεταβολ.{0,45}εμβαδ"),
    ("DER.RATE_OF_CHANGE_ANGLE", r"ρυθμ.{0,45}μεταβολ.{0,45}γωνί"),
    ("DER.RATE_OF_CHANGE", r"ρυθμ.{0,45}μεταβολ"),
    ("OPT.MODELING", r"συναρτήσει.{0,80}(?:x|t)|(?:εμβαδόν|όγκος|απόσταση).{0,50}ως συνάρτηση"),
    ("FUN.FORMULA_FROM_DERIVATIVE", r"(?:f|g|h)'.{0,30}=(|\\(|\\+)"), 
    ("FUN.FORMULA_FROM_INTEGRAL", r"\\(?:d?int).{0,30}dt"),
    ("DER.DEFINITION", r"μέσω ορίου|ορισμό της παραγώγου"),
    ("THM.MVT_APPLICATION", r"(?:τουλάχιστον ένα|υπάρχει).{0,40}\\xi.{0,60}f'\\(\\xi\\)"),
    ("THM.ROLLE_APPLICATION", r"(?:τουλάχιστον ένα|υπάρχει).{0,40}\\xi.{0,60}f'\\(\\xi\\)\s*=\s*0"),
    ("THM.FERMAT_APPLICATION", r"εσωτερικό.{0,40}ακρότατο"),
]"""
original = original.replace(']', rules_append, 1) # This targets OUTCOME_RULES because it's the second ]

# SPECIALISATION_PRIORITY append
spec_append = """    "DER.RATE_OF_CHANGE_AREA",
    "DER.RATE_OF_CHANGE_ANGLE",
)"""
original = original.replace(')', spec_append, 1)

# Modify PARENT_TAGS
parent_append = """    "DER.RATE_OF_CHANGE_AREA": "DER.RATE_OF_CHANGE",
    "DER.RATE_OF_CHANGE_ANGLE": "DER.RATE_OF_CHANGE",
    "FUN.FORMULA_FROM_DERIVATIVE": "FUN.FORMULA",
    "FUN.FORMULA_FROM_INTEGRAL": "FUN.FORMULA",
}"""
original = original.replace('}', parent_append, 1)

# Extract Themes
original = original.replace('def extract_themes(lines: list[str]) -> list[tuple[int, int, int, str]]:', 'def extract_themes(lines: list[str], level: str) -> list[tuple[int, int, int, str]]:')
original = original.replace('if line.strip() == r"\\begin{thema}{Β}":', 'if line.strip() == rf"\\begin{{thema}}{{{level}}}":')
original = original.replace('raise ValueError(r"Βρέθηκε \begin{thema}{Β} χωρίς αντίστοιχο \end{thema}.")', 'raise ValueError(f"Βρέθηκε \\begin{{thema}}{{{level}}} χωρίς αντίστοιχο \\end{{thema}}.")')

# Schema change
schema_old = """        CREATE TABLE catalog_themes (
            theme_id TEXT PRIMARY KEY,
            source_id INTEGER NOT NULL,
            number INTEGER NOT NULL UNIQUE,
            source_start_line INTEGER NOT NULL,
            source_end_line INTEGER NOT NULL,
            presentation_code TEXT NOT NULL,
            tex TEXT NOT NULL,"""
schema_new = """        CREATE TABLE catalog_themes (
            theme_id TEXT PRIMARY KEY,
            source_id INTEGER NOT NULL,
            level TEXT NOT NULL CHECK(level IN ('B', 'C', 'D')),
            number INTEGER NOT NULL,
            source_start_line INTEGER NOT NULL,
            source_end_line INTEGER NOT NULL,
            presentation_code TEXT NOT NULL,
            tex TEXT NOT NULL,
            UNIQUE(level, number),"""
original = original.replace(schema_old, schema_new)

# Build database logic
build_old = """def build_database() -> tuple[int, int, int, int]:
    lines = SOURCE.read_text(encoding="utf-8").splitlines(keepends=True)
    themes = extract_themes(lines)
    if len(themes) != 120:
        raise ValueError(f"Αναμένονταν 120 Θέματα Β, βρέθηκαν {len(themes)}.")

    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    CSV_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    try:
        initialise_schema(connection)
        digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
        imported_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        connection.execute(
            "INSERT INTO catalog_sources(relative_path, sha256, imported_at) VALUES (?, ?, ?)",
            (SOURCE.name, digest, imported_at),
        )
        source_id = connection.execute("SELECT source_id FROM catalog_sources").fetchone()[0]"""

build_new = """def build_database() -> tuple[int, int, int, int]:
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    CSV_OUTPUT_B.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    
    subquestion_count = task_count = manual_count = 0
    total_themes = 0
    
    try:
        initialise_schema(connection)
        labels = {code: label for code, _, _, label, _ in TAGS}
        
        for source_file, level, expected_count, csv_out in [(SOURCE_B, 'B', 120, CSV_OUTPUT_B), (SOURCE_C, 'C', -1, CSV_OUTPUT_C)]:
            lines = source_file.read_text(encoding="utf-8").splitlines(keepends=True)
            themes = extract_themes(lines, level)
            if expected_count > 0 and len(themes) != expected_count:
                print(f"Προειδοποίηση: Αναμένονταν {expected_count} Θέματα {level}, βρέθηκαν {len(themes)}.")
            total_themes += len(themes)
            
            digest = hashlib.sha256(source_file.read_bytes()).hexdigest()
            imported_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
            connection.execute(
                "INSERT INTO catalog_sources(relative_path, sha256, imported_at) VALUES (?, ?, ?)",
                (source_file.name, digest, imported_at),
            )
            source_id = connection.execute("SELECT source_id FROM catalog_sources WHERE relative_path = ?", (source_file.name,)).fetchone()[0]
            
            # Insert tags only once (we can do it on first iteration or ignore on conflict, but it's empty so just insert once before loop is better. Let's do INSERT OR IGNORE)
            connection.executemany(
                "INSERT OR IGNORE INTO catalog_tags(code, kind, category, label, description) VALUES (?, ?, ?, ?, ?)", TAGS
            )

            csv_rows = []

            for number, start_line, end_line, theme_tex in themes:
                theme_id = f"{level}{number:03d}"
                presentation = source_code(theme_tex)
                connection.execute(
                    \"\"\"INSERT INTO catalog_themes
                       (theme_id, source_id, level, number, source_start_line, source_end_line, presentation_code, tex)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)\"\"\",
                    (theme_id, source_id, level, number, start_line, end_line, presentation, theme_tex),
                )
                connection.execute(
                    "INSERT INTO catalog_theme_tags(theme_id, tag_code) VALUES (?, ?)", (theme_id, presentation)
                )

                for subquestion in extract_subquestions(number, start_line, theme_tex):
                    subquestion_count += 1
                    subquestion_id = f"{theme_id}.{subquestion.ordinal}"
                    connection.execute(
                        \"\"\"INSERT INTO catalog_subquestions
                           (subquestion_id, theme_id, ordinal, source_start_line, source_end_line, tex)
                           VALUES (?, ?, ?, ?, ?, ?)\"\"\",
                        (
                            subquestion_id,
                            theme_id,
                            subquestion.ordinal,
                            subquestion.start_line,
                            subquestion.end_line,
                            subquestion.tex,
                        ),
                    )
                    outcomes, methods = classify(subquestion.tex)
                    for task_ordinal, outcome in enumerate(outcomes, start=1):
                        task_count += 1
                        task_id = f"{subquestion_id}.{task_ordinal}"
                        status = "needs-review" if outcome == "REVIEW.MANUAL" else "draft-auto"
                        manual_count += status == "needs-review"
                        connection.execute(
                            \"\"\"INSERT INTO catalog_tasks
                               (task_id, subquestion_id, ordinal, primary_tag_code, classification_status)
                               VALUES (?, ?, ?, ?, ?)\"\"\",
                            (task_id, subquestion_id, task_ordinal, outcome, status),
                        )
                        connection.execute(
                            "INSERT INTO catalog_task_tags(task_id, tag_code, role) VALUES (?, ?, 'primary')",
                            (task_id, outcome),
                        )
                        parent = PARENT_TAGS.get(outcome)
                        if parent:
                            connection.execute(
                                "INSERT INTO catalog_task_tags(task_id, tag_code, role) VALUES (?, ?, 'secondary')",
                                (task_id, parent),
                            )
                        for method in methods:
                            connection.execute(
                                "INSERT INTO catalog_task_tags(task_id, tag_code, role) VALUES (?, ?, 'method')",
                                (task_id, method),
                            )
                        csv_rows.append(
                            {
                                "task_id": task_id,
                                "theme_id": theme_id,
                                "subquestion_id": subquestion_id,
                                "source_lines": f"{subquestion.start_line}-{subquestion.end_line}",
                                "primary_code": outcome,
                                "primary_label": labels[outcome],
                                "method_codes": ";".join(methods),
                                "classification_status": status,
                                "subquestion_tex": subquestion.tex.replace("\\n", " "),
                            }
                        )
            
            if csv_rows:
                with csv_out.open("w", encoding="utf-8", newline="") as handle:
                    writer = csv.DictWriter(handle, fieldnames=list(csv_rows[0]))
                    writer.writeheader()
                    writer.writerows(csv_rows)
                    
        connection.commit()
    finally:
        connection.close()
    
    return total_themes, subquestion_count, task_count, manual_count"""

# We need to replace the entire build_database block and the CSV write logic after it.
# To do this safely, we will use a regex.
original = re.sub(r'def build_database.*', build_new, original, flags=re.DOTALL)

Path('database/build_catalogue.py').write_text(original, encoding='utf-8')
