#!/usr/bin/env python3
"""Build the searchable catalogue for the questions in ``themata_B.tex`` and ``themata_C.tex``.

The input is never modified.  The script rebuilds only the catalogue tables
whose names begin with ``catalog_`` inside ``Themata.db``; any pre-existing
tables in that database are intentionally left intact.

Usage:
    python3 database/build_catalogue.py
"""

from __future__ import annotations

import csv
import hashlib
import re
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_B = ROOT / "themata_B.tex"
SOURCE_C = ROOT / "themata_C.tex"
SOURCE_D = ROOT / "themata_D.tex"
DATABASE = ROOT / "Themata.db"
CSV_OUTPUT_B = Path(__file__).resolve().parent / "themata_B_catalogue.csv"
CSV_OUTPUT_C = Path(__file__).resolve().parent / "themata_C_catalogue.csv"
CSV_OUTPUT_D = Path(__file__).resolve().parent / "themata_D_catalogue.csv"


@dataclass(frozen=True)
class Subquestion:
    theme_number: int
    ordinal: int
    start_line: int
    end_line: int
    tex: str


# code, kind, group, Greek label, short definition
TAGS = [
    ("FUN.DOM", "outcome", "Συναρτήσεις", "Πεδίο ορισμού", "Εύρεση ή αιτιολόγηση του πεδίου ορισμού."),
    ("FUN.RANGE", "outcome", "Συναρτήσεις", "Σύνολο τιμών", "Εύρεση του συνόλου τιμών."),
    ("FUN.FORMULA", "outcome", "Συναρτήσεις", "Τύπος συνάρτησης", "Ορισμός ή προσδιορισμός τύπου συνάρτησης."),
    ("FUN.VALUE", "outcome", "Συναρτήσεις", "Τιμές συνάρτησης", "Υπολογισμός συγκεκριμένων τιμών συνάρτησης."),
    ("FUN.COMPOSITION", "outcome", "Συναρτήσεις", "Σύνθεση συναρτήσεων", "Ορισμός, πεδίο ορισμού ή τιμή σύνθεσης."),
    ("FUN.OPERATIONS", "outcome", "Συναρτήσεις", "Πράξεις συναρτήσεων", "Άθροισμα, γινόμενο, πηλίκο ή άλλη πράξη συναρτήσεων."),
    ("FUN.EQUALITY", "outcome", "Συναρτήσεις", "Ισότητα συναρτήσεων", "Έλεγχος ισότητας ή κοινού πεδίου δύο συναρτήσεων."),
    ("FUN.PARAMETER", "outcome", "Συναρτήσεις", "Προσδιορισμός παραμέτρων", "Εύρεση παραμέτρων από δεδομένες ιδιότητες."),
    ("FUN.PARAMETER_FROM_POINT", "outcome", "Συναρτήσεις", "Παράμετρος από σημείο της γραφικής", "Εύρεση παραμέτρου επειδή γνωστό σημείο ανήκει στη γραφική παράσταση."),
    ("FUN.PARAMETER_FROM_CONTINUITY", "outcome", "Συναρτήσεις", "Παράμετρος από συνέχεια", "Εύρεση παραμέτρου από απαίτηση συνέχειας ή παραγωγισιμότητας σε σημείο."),
    ("FUN.INVERSE_EXIST", "outcome", "Αντίστροφη", "Αντιστρεψιμότητα / 1-1", "Έλεγχος ότι μια συνάρτηση αντιστρέφεται."),
    ("FUN.INVERSE_FORMULA", "outcome", "Αντίστροφη", "Τύπος αντίστροφης", "Εύρεση τύπου, πεδίου ή συνόλου τιμών αντίστροφης."),
    ("FUN.INVERSE_VALUE", "outcome", "Αντίστροφη", "Τιμές αντίστροφης", "Υπολογισμός συγκεκριμένων τιμών αντίστροφης."),
    ("FUN.VALUE_COMPARE", "outcome", "Συναρτήσεις", "Σύγκριση τιμών", "Σύγκριση τιμών συνάρτησης από δοσμένες ιδιότητες."),
    ("LIM.CALC", "outcome", "Όρια", "Υπολογισμός ορίου", "Υπολογισμός πεπερασμένου, πλευρικού ή απείρου ορίου."),
    ("LIM.INDETERMINACY", "outcome", "Όρια", "Όριο με απροσδιοριστία", "Υπολογισμός ορίου στο οποίο αναφέρεται ρητά απροσδιοριστία."),
    ("LIM.GEOMETRIC_RATIO", "outcome", "Όρια", "Γεωμετρική ερμηνεία ορίου πηλίκου", "Γεωμετρική ερμηνεία ορίου πηλίκου συναρτήσεων."),
    ("CONT.CHECK", "outcome", "Συνέχεια", "Έλεγχος συνέχειας", "Έλεγχος συνέχειας σε σημείο ή διάστημα."),
    ("CONT.EXTEND", "outcome", "Συνέχεια", "Συμπλήρωση συνέχειας", "Προσδιορισμός τιμής ώστε να προκύπτει συνεχής συνάρτηση."),
    ("DIFF.CHECK", "outcome", "Παράγωγος", "Έλεγχος παραγωγισιμότητας", "Έλεγχος παραγωγισιμότητας σε σημείο."),
    ("DIFF.AT_POINT", "outcome", "Παράγωγος", "Παράγωγος σε σημείο", "Υπολογισμός της παραγώγου ή κλίσης σε δεδομένο σημείο."),
    ("DER.MONOTONICITY", "outcome", "Μελέτη συνάρτησης", "Μονοτονία", "Μελέτη αύξησης και φθίσης."),
    ("DER.EXTREMA", "outcome", "Μελέτη συνάρτησης", "Ακρότατα", "Τοπικά ή ολικά ακρότατα συνάρτησης."),
    ("DER.CRITICAL", "outcome", "Μελέτη συνάρτησης", "Κρίσιμα σημεία", "Εντοπισμός κρίσιμων σημείων."),
    ("DER.TANGENT", "outcome", "Παράγωγος", "Εφαπτομένη", "Εξίσωση ή ιδιότητα εφαπτομένης."),
    ("DER.TANGENT_AT_POINT", "outcome", "Παράγωγος", "Εφαπτομένη σε γνωστό σημείο", "Εφαπτομένη σε σημείο με γνωστή τετμημένη ή σημείο επαφής."),
    ("DER.TANGENT_GIVEN_ORDINATE", "outcome", "Παράγωγος", "Εφαπτομένη με δοσμένη τεταγμένη", "Εύρεση εφαπτομένης σε σημείο με δοσμένη τεταγμένη."),
    ("DER.TANGENT_GIVEN_SLOPE", "outcome", "Παράγωγος", "Εφαπτομένη με δοσμένη κλίση", "Εύρεση εφαπτομένης με γνωστό συντελεστή διεύθυνσης."),
    ("DER.TANGENT_PARALLEL", "outcome", "Παράγωγος", "Εφαπτομένη παράλληλη", "Εφαπτομένη παράλληλη σε δοσμένη ευθεία ή χορδή."),
    ("DER.TANGENT_PERPENDICULAR", "outcome", "Παράγωγος", "Εφαπτομένη κάθετη", "Εφαπτομένη κάθετη σε δοσμένη ευθεία ή καμπύλη."),
    ("DER.TANGENT_THROUGH_POINT", "outcome", "Παράγωγος", "Εφαπτομένη από δοσμένο σημείο", "Εφαπτομένη που διέρχεται από δοσμένο σημείο."),
    ("DER.TANGENT_PARAMETER_THROUGH_POINT", "outcome", "Παράγωγος", "Παράμετρος: εφαπτομένη από σημείο", "Εύρεση παραμέτρου ώστε εφαπτομένη να διέρχεται από δοσμένο σημείο."),
    ("DER.TANGENT_PARAMETER_PERPENDICULAR", "outcome", "Παράγωγος", "Παράμετρος: εφαπτομένη κάθετη", "Εύρεση παραμέτρου ώστε εφαπτομένη να είναι κάθετη σε δοσμένη γραμμή ή καμπύλη."),
    ("DER.CONVEXITY", "outcome", "Μελέτη συνάρτησης", "Κυρτότητα / κοιλότητα", "Μελέτη κυρτότητας ή κοιλότητας."),
    ("DER.INFLECTION", "outcome", "Μελέτη συνάρτησης", "Σημείο καμπής", "Εύρεση ή έλεγχος σημείων καμπής."),
    ("GRF.ASYMPTOTES", "outcome", "Γραφική παράσταση", "Ασύμπτωτες", "Κατακόρυφες, οριζόντιες ή πλάγιες ασύμπτωτες."),
    ("GRF.INTERSECTIONS", "outcome", "Γραφική παράσταση", "Τομές γραφικής", "Τομές με άξονες ή άλλες γραμμές."),
    ("GRF.SIGN", "outcome", "Γραφική παράσταση", "Πρόσημο συνάρτησης", "Μελέτη θετικότητας ή αρνητικότητας."),
    ("GRF.SKETCH", "outcome", "Γραφική παράσταση", "Χάραξη γραφικής", "Σχεδίαση ή ποιοτική χάραξη γραφικής παράστασης."),
    ("EQ.SOLVE", "outcome", "Εξισώσεις", "Λύση εξίσωσης", "Αλγεβρική ή γραφική λύση εξίσωσης."),
    ("EQ.EXISTENCE", "outcome", "Εξισώσεις", "Ύπαρξη ρίζας", "Απόδειξη ύπαρξης λύσης ή ρίζας."),
    ("EQ.UNIQUENESS", "outcome", "Εξισώσεις", "Μοναδικότητα ρίζας", "Απόδειξη μοναδικότητας λύσης ή ρίζας."),
    ("EQ.ROOT_COUNT", "outcome", "Εξισώσεις", "Πλήθος ριζών", "Μελέτη πλήθους ριζών, συχνά με παράμετρο."),
    ("INEQ.SOLVE", "outcome", "Ανισώσεις", "Λύση ανίσωσης", "Λύση ανίσωσης."),
    ("INEQ.PROVE", "outcome", "Ανισώσεις", "Απόδειξη ανίσωσης", "Απόδειξη ότι μια ανίσωση ισχύει."),
    ("INT.COMPUTE", "outcome", "Ολοκληρώματα", "Υπολογισμός ολοκληρώματος", "Υπολογισμός ορισμένου ολοκληρώματος."),
    ("INT.AREA", "outcome", "Ολοκληρώματα", "Εμβαδόν χωρίου", "Εύρεση ή έκφραση εμβαδού χωρίου."),
    ("INT.AREA_CURVE_AXIS", "outcome", "Ολοκληρώματα", "Εμβαδόν μεταξύ καμπύλης και αξόνων", "Εμβαδόν με όριο την καμπύλη και έναν ή δύο άξονες."),
    ("INT.AREA_BETWEEN_CURVES", "outcome", "Ολοκληρώματα", "Εμβαδόν μεταξύ δύο καμπυλών", "Εμβαδόν μεταξύ δύο γραφικών παραστάσεων συναρτήσεων."),
    ("INT.AREA_CURVE_LINE", "outcome", "Ολοκληρώματα", "Εμβαδόν μεταξύ καμπύλης και ευθείας", "Εμβαδόν με όριο καμπύλη και ευθεία, εφαπτομένη ή ασύμπτωτη."),
    ("INT.GEOMETRIC", "outcome", "Ολοκληρώματα", "Γεωμετρικός υπολογισμός", "Υπολογισμός ολοκληρώματος ή εμβαδού με γεωμετρία."),
    ("INT.ESTIMATE", "outcome", "Ολοκληρώματα", "Εκτίμηση ολοκληρώματος", "Απόδειξη φράγματος για ολοκλήρωμα ή εμβαδόν."),
    ("REL.FUNCTIONAL", "outcome", "Συναρτησιακές σχέσεις", "Συναρτησιακή σχέση", "Αξιοποίηση συναρτησιακής σχέσης για προσδιορισμό συνάρτησης."),
    ("OPT.OPTIMIZATION", "outcome", "Εφαρμογές", "Βελτιστοποίηση", "Μεγιστοποίηση ή ελαχιστοποίηση μεγέθους σε εφαρμογή."),
    ("THM.HYPOTHESES", "outcome", "Θεωρήματα", "Έλεγχος υποθέσεων θεωρήματος", "Έλεγχος των προϋποθέσεων ενός θεωρήματος."),
    ("THM.BOLZANO_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Bolzano", "Απόδειξη ύπαρξης ρίζας με ρητή εφαρμογή του Bolzano."),
    ("THM.INTERPOLATION", "outcome", "Θεωρήματα", "Κριτήριο Παρεμβολής", "Χρήση του κριτηρίου παρεμβολής για ύπαρξη τιμής."),
    ("REVIEW.MANUAL", "outcome", "Έλεγχος", "Χειροκίνητη ταξινόμηση", "Το αυτόματο πέρασμα δεν αναγνώρισε σαφές ζητούμενο."),
    ("METH.BOLZANO", "method", "Μέθοδοι", "Θεώρημα Bolzano", "Ρητή χρήση του θεωρήματος Bolzano."),
    ("METH.ROLLE", "method", "Μέθοδοι", "Θεώρημα Rolle", "Ρητή χρήση του θεωρήματος Rolle."),
    ("METH.MVT", "method", "Μέθοδοι", "Θεώρημα Μέσης Τιμής", "Ρητή χρήση του Θ. Μέσης Τιμής."),
    ("METH.LHOPITAL", "method", "Μέθοδοι", "Κανόνας De L'Hospital", "Ρητή χρήση του κανόνα De L'Hospital."),
    ("METH.GRAPHICAL", "method", "Μέθοδοι", "Γραφική ανάγνωση", "Απάντηση με αξιοποίηση γραφήματος ή σχήματος."),
    ("METH.GEOMETRY", "method", "Μέθοδοι", "Γεωμετρική μέθοδος", "Απάντηση με στοιχειώδη γεωμετρία ή γεωμετρική ερμηνεία."),
    ("METH.BY_PARTS", "method", "Μέθοδοι", "Ολοκλήρωση κατά παράγοντες", "Ρητή χρήση ολοκλήρωσης κατά παράγοντες."),
    ("METH.SUBSTITUTION", "method", "Μέθοδοι", "Αλλαγή μεταβλητής", "Ρητή χρήση αλλαγής μεταβλητής ή αντικατάστασης στο ολοκλήρωμα."),
    ("SRC.FORMULA", "source", "Πηγή", "Αναλυτική εκφώνηση", "Δίνεται κυρίως αναλυτικός τύπος ή λεκτική εκφώνηση."),
    ("SRC.FUNCTION_GRAPH", "source", "Πηγή", "Γράφημα συνάρτησης", "Δίνεται γράφημα της f ή άλλης συνάρτησης."),
    ("SRC.DERIVATIVE_GRAPH", "source", "Πηγή", "Γράφημα πρώτης παραγώγου", "Δίνεται γράφημα της f'."),
    ("SRC.SECOND_DERIVATIVE_GRAPH", "source", "Πηγή", "Γράφημα δεύτερης παραγώγου", "Δίνεται γράφημα της f''."),
    ("SRC.MODEL", "source", "Πηγή", "Γεωμετρική/πρακτική μοντελοποίηση", "Η εκφώνηση ξεκινά από γεωμετρικό ή πρακτικό πλαίσιο."),
    # ΝΕΑ TAGS ΓΙΑ ΘΕΜΑ Γ:
    ("DER.RATE_OF_CHANGE", "outcome", "Παράγωγος", "Ρυθμός μεταβολής", "Εύρεση ρυθμού μεταβολής μεγέθους ή συντεταγμένης."),
    ("DER.RATE_OF_CHANGE_AREA", "outcome", "Παράγωγος", "Ρυθμός μεταβολής εμβαδού", "Εύρεση ρυθμού μεταβολής εμβαδού."),
    ("DER.RATE_OF_CHANGE_ANGLE", "outcome", "Παράγωγος", "Ρυθμός μεταβολής γωνίας", "Εύρεση ρυθμού μεταβολής γωνίας."),
    ("DER.DEFINITION", "outcome", "Παράγωγος", "Ορισμός παραγώγου", "Χρήση του ορισμού (ορίου) για την εύρεση της παραγώγου."),
    ("OPT.MODELING", "outcome", "Εφαρμογές", "Μοντελοποίηση προβλήματος", "Δημιουργία τύπου συνάρτησης προς μελέτη ακροτάτων (βελτιστοποίηση)."),
    ("FUN.FORMULA_FROM_DERIVATIVE", "outcome", "Συναρτησιακές σχέσεις", "Τύπος από διαφορική", "Εύρεση τύπου συνάρτησης με επίλυση σχέσης που περιέχει την παράγωγο."),
    ("FUN.FORMULA_FROM_INTEGRAL", "outcome", "Συναρτησιακές σχέσεις", "Τύπος από ολοκλήρωμα", "Εύρεση τύπου συνάρτησης από σχέση με ορισμένο ολοκλήρωμα (σταθερά)."),
    ("THM.MVT_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Θ.Μ.Τ.", "Ζητούμενο που προκύπτει με απευθείας εφαρμογή του Θεωρήματος Μέσης Τιμής."),
    ("THM.ROLLE_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Rolle", "Ζητούμενο που προκύπτει με εφαρμογή του θεωρήματος Rolle."),
    ("THM.FERMAT_APPLICATION", "outcome", "Θεωρήματα", "Εφαρμογή Fermat", "Ζητούμενο που αξιοποιεί το θεώρημα Fermat για τα τοπικά ακρότατα."),
]


def normalise(tex: str) -> str:
    return re.sub(r"\s+", " ", tex.lower()).strip()


def matches(pattern: str, text: str) -> bool:
    return re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL) is not None


# The order is intentionally pedagogical and becomes the order of atomic tasks.
OUTCOME_RULES = [
    ("FUN.DOM", r"πεδίο\s+ορισμού"),
    ("FUN.RANGE", r"σύνολο\s+τιμών"),
    ("FUN.COMPOSITION", r"\\circ|σύνθεσ"),
    ("FUN.OPERATIONS", r"(?:f|g|h)(?:\(x\))?\s*(?:\+|\\cdot|\\times)\s*(?:f|g|h)(?:\(x\))?|\\frac\{f\}\{g\}"),
    ("FUN.EQUALITY", r"συναρτήσ.{0,45}(?:ίσε|ισες|ταυτίζ)|ευρύτερο υποσύνολο"),
    ("FUN.PARAMETER", r"(?:τιμ(?:ή|ές).{0,80}(?:παραμέτρ|\ba\b|\\beta|β)|(?:\ba\b|\\beta|β)\s*=|να ορίσετε τον αριθμό)"),
    ("FUN.PARAMETER_FROM_POINT", r"(?:παραμέτρ|\ba\b|\\beta|β).{0,120}(?:ανήκει|διέρχεται).{0,80}(?:c_|γραφική)|(?:ανήκει|διέρχεται).{0,120}(?:παραμέτρ|\ba\b|\\beta|β)"),
    ("FUN.PARAMETER_FROM_CONTINUITY", r"(?:συνεχ|παραγωγισ|παραγωγίσιμ).{0,120}(?:παραμέτρ|\ba\b|\\beta|β)|(?:παραμέτρ|\ba\b|\\beta|β).{0,120}(?:συνεχ|παραγωγισ|παραγωγίσιμ)"),
    ("FUN.INVERSE_EXIST", r"αντιστρ(?:έ|ε)φ|αντιστρ(?:έ|ε)ψ|1-1|ένα-προς-ένα"),
    ("FUN.INVERSE_FORMULA", r"(?:αντίστροφ|\^\{-1\}).{0,100}(?:τύπο|τύπος|πεδίο ορισμού|σύνολο τιμών)|(?:τύπο|τύπος|πεδίο ορισμού|σύνολο τιμών).{0,100}(?:αντίστροφ|\^\{-1\})|(?:αντιστρ(?:έ|ε)φ|αντιστρ(?:έ|ε)ψ).{0,150}(?:βρείτε|να βρεθεί).{0,50}(?:αντίστροφ|\^\{-1\})|\^\{-1\}\s*\([^)]*\)\s*="),
    ("FUN.INVERSE_VALUE", r"(?:βρείτε|υπολογίστε).{0,100}(?:f|g|h)\^\{-1\}\s*\("),
    ("FUN.FORMULA", r"τύπος? της συνάρτησης|τύπος? της είναι|ορίσετε τη συνάρτηση|ορίσετε τον τύπο|προσδιορίσετε τον τύπο"),
    ("FUN.VALUE", r"(?:βρείτε|υπολογίστε).{0,35}(?:f|g|h)\s*\("),
    ("FUN.VALUE_COMPARE", r"μπορείτε να πείτε αν|(?:f|g|h)\s*\([^)]*\)\s*(?:>|<)"),
    ("REL.FUNCTIONAL", r"συναρτησιακή σχέση"),
    ("LIM.CALC", r"\\lim|όριο"),
    ("LIM.INDETERMINACY", r"απροσδιοριστ"),
    ("LIM.GEOMETRIC_RATIO", r"(?:γεωμετρικ.{0,80}(?:\\lim|όριο)|(?:\\lim|όριο).{0,120}γεωμετρικ)"),
    ("CONT.CHECK", r"συνεχ(?:ής|εια)"),
    ("CONT.EXTEND", r"ώστε.{0,90}συνεχ|συμπληρ.{0,70}συνεχ"),
    ("DIFF.CHECK", r"παραγωγίσιμ|παραγωγισιμ"),
    ("DIFF.AT_POINT", r"(?:τιμή της )?[fgh]'\s*\(|(?:παραγώγ|κλίση).{0,60}(?:στο|τιμή|σημείο)"),
    ("DER.MONOTONICITY", r"μονοτον|γνησίως\s+(?:αύξ|φθίν)"),
    ("DER.EXTREMA", r"ακρ(?:ό|ο)τ|(?:ολικ|τοπικ).{0,25}(?:ελάχισ|μέγισ)|(?:ελάχισ|μέγισ).{0,25}(?:συνάρτησ|της\s+f)"),
    ("DER.CRITICAL", r"κρίσιμα σημεία"),
    ("DER.TANGENT_PARAMETER_PERPENDICULAR", r"(?:παραμέτρ|\\lambda|λ).{0,140}εφαπτομέν.{0,140}κάθετ|εφαπτομέν.{0,140}κάθετ.{0,140}(?:παραμέτρ|\\lambda|λ)"),
    ("DER.TANGENT_PARAMETER_THROUGH_POINT", r"(?:παραμέτρ|\\lambda|λ).{0,140}εφαπτομέν.{0,140}διέρχεται|εφαπτομέν.{0,140}διέρχεται.{0,140}(?:παραμέτρ|\\lambda|λ)"),
    ("DER.TANGENT_GIVEN_ORDINATE", r"εφαπτομέν.{0,100}τεταγμέν|τεταγμέν.{0,100}εφαπτομέν"),
    ("DER.TANGENT_GIVEN_SLOPE", r"εφαπτομέν.{0,100}(?:κλίση|συντελεστ.{0,30}διεύθυνσ)|(?:κλίση|συντελεστ.{0,30}διεύθυνσ).{0,100}εφαπτομέν"),
    ("DER.TANGENT_PERPENDICULAR", r"εφαπτομέν.{0,100}κάθετ|κάθετ.{0,100}εφαπτομέν"),
    ("DER.TANGENT_PARALLEL", r"εφαπτομέν.{0,100}παράλληλ|παράλληλ.{0,100}εφαπτομέν"),
    ("DER.TANGENT_THROUGH_POINT", r"εφαπτομέν.{0,120}διέρχεται από|εφαπτομέν.{0,120}αρχή των αξόνων"),
    ("DER.TANGENT_AT_POINT", r"εφαπτομέν.{0,100}(?:στο σημείο|τετμημένη|στο \$?x)"),
    ("DER.TANGENT", r"εφαπτομέν"),
    ("DER.CONVEXITY", r"κυρτότ|κοίλ|δεύτερ.{0,25}παραγώγ"),
    ("DER.INFLECTION", r"σημε(?:ίο|ία) καμπής|σημείο της καμπής"),
    ("GRF.ASYMPTOTES", r"ασύμπτωτ"),
    ("GRF.INTERSECTIONS", r"σημεία? τομής|τέμνει"),
    ("GRF.SIGN", r"πρόσημο|αυστηρά θετικ|αυστηρά αρνητικ"),
    ("GRF.SKETCH", r"χαράξ|σχεδιάστε πρόχειρα"),
    ("EQ.ROOT_COUNT", r"πλήθος.{0,45}ριζ|πόσα.{0,45}(?:ρίζ|διαφορετικ)|εξίσωση.{0,80}(?:αδύνατη|ακριβώς δύο λύσ)"),
    ("EQ.UNIQUENESS", r"(?:μοναδικ|ακριβώς μία|μόνο ένα).{0,75}(?:ρίζ|λύσ|τέτοιο)|(?:ρίζ|λύσ).{0,75}(?:μοναδικ|ακριβώς μία)"),
    ("EQ.EXISTENCE", r"(?:εξίσωση.{0,90}(?:τουλάχιστον μία|υπάρχει).{0,50}(?:ρίζ|λύσ)|(?:τουλάχιστον μία|υπάρχει).{0,50}(?:ρίζ|λύσ|τέτοιο)|λαμβάνει την τιμή.{0,70}(?:τουλάχιστον|υπάρχει))"),
    ("EQ.SOLVE", r"λύστε.{0,35}εξίσωση|λύσετε.{0,35}εξίσωση"),
    ("INEQ.SOLVE", r"λύστε.{0,35}ανίσωση|λύσετε.{0,35}ανίσωση"),
    ("INEQ.PROVE", r"(?:δείξ(?:τε|ετε)|αποδείξ(?:τε|ετε)).{0,240}(?:\\(?:ge|le)q?(?![a-z])|≥|≤|\\neq(?![a-z]))|να αποδείξετε ότι ισχύει"),
    ("INT.COMPUTE", r"\\(?:d?int)|ολοκλήρωμα"),
    ("INT.AREA_BETWEEN_CURVES", r"(?:εμβαδ|επιφάνει).{0,180}(?:δύο καμπύλ|c_f.{0,100}c_g|c_g.{0,100}c_f|c_f.{0,100}c_\{?f\^\{-1\}|c_\{?f\^\{-1\}.{0,100}c_f)"),
    ("INT.AREA_CURVE_AXIS", r"(?:εμβαδ|επιφάνει).{0,180}(?:άξον|x'x|y'y)"),
    ("INT.AREA_CURVE_LINE", r"(?:εμβαδ|επιφάνει).{0,180}(?:ευθεία|εφαπτομέν|ασύμπτωτ)"),
    ("INT.AREA", r"εμβαδ|επιφάνει"),
    ("INT.GEOMETRIC", r"γεωμετρικ|στοιχειώδη γεωμετρία"),
    ("INT.ESTIMATE", r"(?:\\(?:d?int).{0,100}(?:<|>|\\le|\\ge)|(?:<|>|\\le|\\ge).{0,100}\\(?:d?int))"),
    ("OPT.OPTIMIZATION", r"(?:εμβαδ|παράθυρ|απόσταση).{0,80}(?:ελάχισ|μέγισ)|μεγιστοποι|ελαχιστοποι|πιο κοντά"),
    ("THM.HYPOTHESES", r"υποθέσεις του θεωρήματος"),
    ("THM.BOLZANO_APPLICATION", r"bolzano"),
    ("THM.INTERPOLATION", r"κριτήριο παρεμβολής|(?:συνεχ|συνέχεια).{0,200}(?:υπάρχει|λαμβάνει την τιμή)|(?:υπάρχει|λαμβάνει την τιμή).{0,200}(?:συνεχ|συνέχεια)"),
    
    # ΝΕΟΙ ΚΑΝΟΝΕΣ
    ("DER.RATE_OF_CHANGE_AREA", r"ρυθμ.{0,45}μεταβολ.{0,45}εμβαδ"),
    ("DER.RATE_OF_CHANGE_ANGLE", r"ρυθμ.{0,45}μεταβολ.{0,45}γωνί"),
    ("DER.RATE_OF_CHANGE", r"ρυθμ.{0,45}μεταβολ"),
    ("OPT.MODELING", r"συναρτήσει.{0,80}(?:x|t)|(?:εμβαδόν|όγκος|απόσταση).{0,50}ως συνάρτηση"),
    ("FUN.FORMULA_FROM_DERIVATIVE", r"(?:f|g|h)'.{0,30}="),
    ("FUN.FORMULA_FROM_INTEGRAL", r"\\(?:d?int).{0,30}dt"),
    ("DER.DEFINITION", r"μέσω ορίου|ορισμό της παραγώγου"),
    ("THM.MVT_APPLICATION", r"(?:τουλάχιστον ένα|υπάρχει).{0,40}\\xi.{0,60}f'\(\\xi\)"),
    ("THM.ROLLE_APPLICATION", r"(?:τουλάχιστον ένα|υπάρχει).{0,40}\\xi.{0,60}f'\(\\xi\)\s*=\s*0"),
    ("THM.FERMAT_APPLICATION", r"εσωτερικό.{0,40}ακρότατο"),
]

METHOD_RULES = [
    ("METH.BOLZANO", r"bolzano"),
    ("METH.ROLLE", r"rolle"),
    ("METH.MVT", r"μέσης τιμής"),
    ("METH.LHOPITAL", r"l'hospital|de l'hospital"),
    ("METH.GRAPHICAL", r"με βάση (?:το )?(?:σχήμα|γράφημα)|παρατηρώντας (?:το )?(?:σχήμα|γράφημα)|αξιοποιώντας (?:το )?(?:σχήμα|γράφημα)|χρησιμοποιώντας αποκλειστικά το σχήμα|γραφικά"),
    ("METH.GEOMETRY", r"γεωμετρικ|στοιχειώδη γεωμετρία"),
    ("METH.BY_PARTS", r"κατά παράγοντες"),
    ("METH.SUBSTITUTION", r"αλλαγή μεταβλητής|αντικατάσταση"),
]


# A specialised outcome replaces its broad parent as the primary task.  The
# parent is retained as a secondary tag when the database is written.
PARENT_TAGS = {
    "FUN.PARAMETER_FROM_POINT": "FUN.PARAMETER",
    "FUN.PARAMETER_FROM_CONTINUITY": "FUN.PARAMETER",
    "LIM.INDETERMINACY": "LIM.CALC",
    "LIM.GEOMETRIC_RATIO": "LIM.CALC",
    "DER.TANGENT_AT_POINT": "DER.TANGENT",
    "DER.TANGENT_GIVEN_ORDINATE": "DER.TANGENT",
    "DER.TANGENT_GIVEN_SLOPE": "DER.TANGENT",
    "DER.TANGENT_PARALLEL": "DER.TANGENT",
    "DER.TANGENT_PERPENDICULAR": "DER.TANGENT",
    "DER.TANGENT_THROUGH_POINT": "DER.TANGENT",
    "DER.TANGENT_PARAMETER_THROUGH_POINT": "DER.TANGENT",
    "DER.TANGENT_PARAMETER_PERPENDICULAR": "DER.TANGENT",
    "INT.AREA_CURVE_AXIS": "INT.AREA",
    "INT.AREA_BETWEEN_CURVES": "INT.AREA",
    "INT.AREA_CURVE_LINE": "INT.AREA",
    "THM.BOLZANO_APPLICATION": "EQ.EXISTENCE",
    "THM.INTERPOLATION": "EQ.EXISTENCE",
    "DER.RATE_OF_CHANGE_AREA": "DER.RATE_OF_CHANGE",
    "DER.RATE_OF_CHANGE_ANGLE": "DER.RATE_OF_CHANGE",
    "FUN.FORMULA_FROM_DERIVATIVE": "FUN.FORMULA",
    "FUN.FORMULA_FROM_INTEGRAL": "FUN.FORMULA",
}

# These are mutually exclusive variants of the same atomic demand.  A more
# constrained formulation wins over a broader one.
SPECIALISATION_PRIORITY = (
    "DER.TANGENT_PARAMETER_PERPENDICULAR",
    "DER.TANGENT_PARAMETER_THROUGH_POINT",
    "DER.TANGENT_GIVEN_ORDINATE",
    "DER.TANGENT_GIVEN_SLOPE",
    "DER.TANGENT_PERPENDICULAR",
    "DER.TANGENT_PARALLEL",
    "DER.TANGENT_THROUGH_POINT",
    "DER.TANGENT_AT_POINT",
    "INT.AREA_BETWEEN_CURVES",
    "INT.AREA_CURVE_AXIS",
    "INT.AREA_CURVE_LINE",
    "FUN.PARAMETER_FROM_CONTINUITY",
    "FUN.PARAMETER_FROM_POINT",
    "LIM.INDETERMINACY",
    "LIM.GEOMETRIC_RATIO",
    "THM.BOLZANO_APPLICATION",
    "THM.INTERPOLATION",
    "DER.RATE_OF_CHANGE_AREA",
    "DER.RATE_OF_CHANGE_ANGLE",
)


def extract_themes(lines: list[str], level: str) -> list[tuple[int, int, int, str]]:
    """Return (number, start line, end line, raw tex) for every Theme."""
    result = []
    number = 0
    start = None
    for index, line in enumerate(lines):
        if line.strip() == rf"\begin{{thema}}{{{level}}}":
            number += 1
            start = index
        elif start is not None and line.strip() == r"\end{thema}":
            result.append((number, start + 1, index + 1, "".join(lines[start : index + 1])))
            start = None
    if start is not None:
        raise ValueError(rf"Βρέθηκε \begin{{thema}}{{{level}}} χωρίς αντίστοιχο \end{{thema}}.")
    return result


def extract_subquestions(theme_number: int, start_line: int, theme_tex: str, level: str) -> list[Subquestion]:
    """Keep each original ``\\item`` in an ``erwthma`` environment intact."""
    questions: list[Subquestion] = []
    in_environment = False
    buffer: list[str] = []
    item_start = 0
    ordinal = 0
    lines = theme_tex.splitlines(keepends=True)

    def finish(end_line: int) -> None:
        nonlocal buffer, ordinal
        if not buffer:
            return
        ordinal += 1
        questions.append(
            Subquestion(theme_number, ordinal, item_start, end_line, "".join(buffer).strip())
        )
        buffer = []

    for offset, line in enumerate(lines):
        line_number = start_line + offset
        stripped = line.strip()
        if stripped.startswith(r"\begin{erwthma}"):
            in_environment = True
            continue
        if not in_environment:
            continue
        if stripped.startswith(r"\end{erwthma}"):
            finish(line_number - 1)
            in_environment = False
            continue
        item = re.match(r"^\s*\\item\b\s*(.*)$", line)
        if item:
            finish(line_number - 1)
            item_start = line_number
            buffer = [item.group(1)]
        elif buffer:
            buffer.append(line)
    if in_environment:
        raise ValueError(f"Το {level}{theme_number} έχει ανοικτό περιβάλλον erwthma.")
    return questions


def source_code(theme_tex: str) -> str:
    text = normalise(theme_tex)
    if "tikzpicture" in text:
        if "δεύτερης παραγώγου" in text or "f''" in text or r"f^{\prime\prime}" in text:
            return "SRC.SECOND_DERIVATIVE_GRAPH"
        if "παραγώγου" in text or "f'" in text or r"f^{\prime}" in text:
            return "SRC.DERIVATIVE_GRAPH"
        return "SRC.FUNCTION_GRAPH"
    if matches(r"παράθυρ|ορθογωνίου τριγώνου|απόσταση\s+d\(|πιο κοντά", text):
        return "SRC.MODEL"
    return "SRC.FORMULA"


def classify(tex: str) -> tuple[list[str], list[str]]:
    text = normalise(tex)
    outcomes = [code for code, pattern in OUTCOME_RULES if matches(pattern, text)]
    methods = [code for code, pattern in METHOD_RULES if matches(pattern, text)]
    # Preserve order while removing a duplicate caused by overlapping patterns.
    outcomes = list(dict.fromkeys(outcomes))
    methods = list(dict.fromkeys(methods))
    # Keep only the most specific member of each family as a primary outcome.
    for specialised in SPECIALISATION_PRIORITY:
        parent = PARENT_TAGS.get(specialised)
        if specialised not in outcomes or parent is None:
            continue
        siblings = [child for child, candidate_parent in PARENT_TAGS.items() if candidate_parent == parent]
        first_position = min(outcomes.index(code) for code in outcomes if code == parent or code in siblings)
        outcomes = [code for code in outcomes if code != parent and code not in siblings]
        outcomes.insert(first_position, specialised)
    if not outcomes:
        outcomes = ["REVIEW.MANUAL"]
    return outcomes, methods


def initialise_schema(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        PRAGMA foreign_keys = OFF;
        DROP TABLE IF EXISTS catalog_task_tags;
        DROP TABLE IF EXISTS catalog_tasks;
        DROP TABLE IF EXISTS catalog_subquestions;
        DROP TABLE IF EXISTS catalog_theme_tags;
        DROP TABLE IF EXISTS catalog_themes;
        DROP TABLE IF EXISTS catalog_tags;
        DROP TABLE IF EXISTS catalog_sources;

        CREATE TABLE catalog_sources (
            source_id INTEGER PRIMARY KEY,
            relative_path TEXT NOT NULL UNIQUE,
            sha256 TEXT NOT NULL,
            imported_at TEXT NOT NULL
        );

        CREATE TABLE catalog_tags (
            code TEXT PRIMARY KEY,
            kind TEXT NOT NULL CHECK(kind IN ('outcome', 'method', 'source')),
            category TEXT NOT NULL,
            label TEXT NOT NULL,
            description TEXT NOT NULL
        );

        CREATE TABLE catalog_themes (
            theme_id TEXT PRIMARY KEY,
            source_id INTEGER NOT NULL,
            level TEXT NOT NULL CHECK(level IN ('B', 'C', 'D')),
            number INTEGER NOT NULL,
            source_start_line INTEGER NOT NULL,
            source_end_line INTEGER NOT NULL,
            presentation_code TEXT NOT NULL,
            tex TEXT NOT NULL,
            UNIQUE(level, number),
            FOREIGN KEY(source_id) REFERENCES catalog_sources(source_id),
            FOREIGN KEY(presentation_code) REFERENCES catalog_tags(code)
        );

        CREATE TABLE catalog_theme_tags (
            theme_id TEXT NOT NULL,
            tag_code TEXT NOT NULL,
            PRIMARY KEY(theme_id, tag_code),
            FOREIGN KEY(theme_id) REFERENCES catalog_themes(theme_id),
            FOREIGN KEY(tag_code) REFERENCES catalog_tags(code)
        );

        CREATE TABLE catalog_subquestions (
            subquestion_id TEXT PRIMARY KEY,
            theme_id TEXT NOT NULL,
            ordinal INTEGER NOT NULL,
            source_start_line INTEGER NOT NULL,
            source_end_line INTEGER NOT NULL,
            tex TEXT NOT NULL,
            UNIQUE(theme_id, ordinal),
            FOREIGN KEY(theme_id) REFERENCES catalog_themes(theme_id)
        );

        CREATE TABLE catalog_tasks (
            task_id TEXT PRIMARY KEY,
            subquestion_id TEXT NOT NULL,
            ordinal INTEGER NOT NULL,
            primary_tag_code TEXT NOT NULL,
            classification_status TEXT NOT NULL CHECK(classification_status IN ('draft-auto', 'needs-review')),
            UNIQUE(subquestion_id, ordinal),
            FOREIGN KEY(subquestion_id) REFERENCES catalog_subquestions(subquestion_id),
            FOREIGN KEY(primary_tag_code) REFERENCES catalog_tags(code)
        );

        CREATE TABLE catalog_task_tags (
            task_id TEXT NOT NULL,
            tag_code TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('primary', 'secondary', 'method')),
            PRIMARY KEY(task_id, tag_code),
            FOREIGN KEY(task_id) REFERENCES catalog_tasks(task_id),
            FOREIGN KEY(tag_code) REFERENCES catalog_tags(code)
        );

        CREATE INDEX catalog_subquestions_theme_idx ON catalog_subquestions(theme_id, ordinal);
        CREATE INDEX catalog_tasks_primary_idx ON catalog_tasks(primary_tag_code);
        CREATE INDEX catalog_task_tags_tag_idx ON catalog_task_tags(tag_code);
        """
    )


def build_database() -> tuple[int, int, int, int]:
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    CSV_OUTPUT_B.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    
    subquestion_count = task_count = manual_count = 0
    total_themes = 0
    
    try:
        initialise_schema(connection)
        
        # Εισαγωγή tags
        connection.executemany(
            "INSERT INTO catalog_tags(code, kind, category, label, description) VALUES (?, ?, ?, ?, ?)", TAGS
        )
        
        labels = {code: label for code, _, _, label, _ in TAGS}
        
        for source_file, level, csv_out in [(SOURCE_B, 'Β', CSV_OUTPUT_B), (SOURCE_C, 'Γ', CSV_OUTPUT_C), (SOURCE_D, 'Δ', CSV_OUTPUT_D)]:
            if not source_file.exists():
                print(f"Το αρχείο {source_file} δεν βρέθηκε, προσπερνάται.")
                continue
                
            lines = source_file.read_text(encoding="utf-8").splitlines(keepends=True)
            themes = extract_themes(lines, level)
            total_themes += len(themes)
            
            digest = hashlib.sha256(source_file.read_bytes()).hexdigest()
            imported_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
            connection.execute(
                "INSERT INTO catalog_sources(relative_path, sha256, imported_at) VALUES (?, ?, ?)",
                (source_file.name, digest, imported_at),
            )
            source_id = connection.execute("SELECT source_id FROM catalog_sources WHERE relative_path = ?", (source_file.name,)).fetchone()[0]
            
            csv_rows: list[dict[str, str]] = []

            # English equivalents for DB level/IDs since Greek letters might be used in text
            db_level = 'B' if level == 'Β' else ('C' if level == 'Γ' else 'D')

            for number, start_line, end_line, theme_tex in themes:
                theme_id = f"{db_level}{number:03d}"
                presentation = source_code(theme_tex)
                connection.execute(
                    """INSERT INTO catalog_themes
                       (theme_id, source_id, level, number, source_start_line, source_end_line, presentation_code, tex)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (theme_id, source_id, db_level, number, start_line, end_line, presentation, theme_tex),
                )
                connection.execute(
                    "INSERT INTO catalog_theme_tags(theme_id, tag_code) VALUES (?, ?)", (theme_id, presentation)
                )

                for subquestion in extract_subquestions(number, start_line, theme_tex, level):
                    subquestion_count += 1
                    subquestion_id = f"{theme_id}.{subquestion.ordinal}"
                    connection.execute(
                        """INSERT INTO catalog_subquestions
                           (subquestion_id, theme_id, ordinal, source_start_line, source_end_line, tex)
                           VALUES (?, ?, ?, ?, ?, ?)""",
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
                            """INSERT INTO catalog_tasks
                               (task_id, subquestion_id, ordinal, primary_tag_code, classification_status)
                               VALUES (?, ?, ?, ?, ?)""",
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
                                "subquestion_tex": subquestion.tex.replace("\n", " "),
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

    return total_themes, subquestion_count, task_count, manual_count


if __name__ == "__main__":
    themes, subquestions, tasks, manual = build_database()
    print(f"{themes} θέματα, {subquestions} υποερωτήματα, {tasks} ατομικά ζητούμενα.")
    print(f"{manual} ζητούμενα χρειάζονται χειροκίνητη ταξινόμηση.")
    print(f"Βάση: {DATABASE}")
    print(f"CSV B: {CSV_OUTPUT_B}")
    print(f"CSV C: {CSV_OUTPUT_C}")