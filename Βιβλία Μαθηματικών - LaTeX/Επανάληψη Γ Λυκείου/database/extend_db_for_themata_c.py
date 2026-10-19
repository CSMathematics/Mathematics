import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATABASE = ROOT / "Themata.db"

NEW_TAGS = [
    ('DER.RATE_OF_CHANGE', 'outcome', 'Παράγωγος', 'Ρυθμός μεταβολής', 'Εύρεση ρυθμού μεταβολής μεγέθους ή συντεταγμένης.'),
    ('DER.RATE_OF_CHANGE_AREA', 'outcome', 'Παράγωγος', 'Ρυθμός μεταβολής εμβαδού', 'Εύρεση ρυθμού μεταβολής εμβαδού.'),
    ('DER.RATE_OF_CHANGE_ANGLE', 'outcome', 'Παράγωγος', 'Ρυθμός μεταβολής γωνίας', 'Εύρεση ρυθμού μεταβολής γωνίας.'),
    ('DER.DEFINITION', 'outcome', 'Παράγωγος', 'Ορισμός παραγώγου', 'Χρήση του ορισμού (ορίου) για την εύρεση της παραγώγου.'),
    ('OPT.MODELING', 'outcome', 'Εφαρμογές', 'Μοντελοποίηση προβλήματος', 'Δημιουργία τύπου συνάρτησης προς μελέτη ακροτάτων (βελτιστοποίηση).'),
    ('FUN.FORMULA_FROM_DERIVATIVE', 'outcome', 'Συναρτησιακές σχέσεις', 'Τύπος από διαφορική', 'Εύρεση τύπου συνάρτησης με επίλυση σχέσης που περιέχει την παράγωγο.'),
    ('FUN.FORMULA_FROM_INTEGRAL', 'outcome', 'Συναρτησιακές σχέσεις', 'Τύπος από ολοκλήρωμα', 'Εύρεση τύπου συνάρτησης από σχέση με ορισμένο ολοκλήρωμα (σταθερά).'),
    ('THM.MVT_APPLICATION', 'outcome', 'Θεωρήματα', 'Εφαρμογή Θ.Μ.Τ.', 'Ζητούμενο που προκύπτει με απευθείας εφαρμογή του Θεωρήματος Μέσης Τιμής.'),
    ('THM.ROLLE_APPLICATION', 'outcome', 'Θεωρήματα', 'Εφαρμογή Rolle', 'Ζητούμενο που προκύπτει με εφαρμογή του θεωρήματος Rolle.'),
    ('THM.FERMAT_APPLICATION', 'outcome', 'Θεωρήματα', 'Εφαρμογή Fermat', 'Ζητούμενο που αξιοποιεί το θεώρημα Fermat για τα τοπικά ακρότατα.')
]

def extend_database():
    conn = sqlite3.connect(DATABASE)
    try:
        # 1. Προσθήκη στήλης level (Β ή Γ) στον πίνακα catalog_themes
        # Χρησιμοποιούμε pragma table_info για να ελέγξουμε αν υπάρχει ήδη η στήλη
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(catalog_themes)")
        columns = [info[1] for info in cursor.fetchall()]
        
        if 'level' not in columns:
            print("Προσθήκη στήλης 'level' στον πίνακα catalog_themes...")
            cursor.execute("ALTER TABLE catalog_themes ADD COLUMN level TEXT DEFAULT 'B' CHECK(level IN ('B', 'C', 'D'));")
            # Ήδη υπάρχοντα θέματα θα πάρουν αυτόματα την τιμή 'B' λόγω του DEFAULT.
            
        # 2. Εισαγωγή νέων tags για τα Θέματα Γ
        print("Εισαγωγή νέων tags για τα Θέματα Γ...")
        cursor.executemany(
            "INSERT OR IGNORE INTO catalog_tags (code, kind, category, label, description) VALUES (?, ?, ?, ?, ?)",
            NEW_TAGS
        )
        
        conn.commit()
        print("Η επέκταση της βάσης δεδομένων ολοκληρώθηκε επιτυχώς!")
    except Exception as e:
        print(f"Σφάλμα κατά την επέκταση: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    extend_database()
