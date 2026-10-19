import re
from pathlib import Path

path = Path('database/build_catalogue.py')
code = path.read_text(encoding='utf-8')

# Add SOURCE_D and CSV_OUTPUT_D
code = code.replace(
    'SOURCE_C = ROOT / "themata_C.tex"',
    'SOURCE_C = ROOT / "themata_C.tex"\nSOURCE_D = ROOT / "themata_D.tex"'
)
code = code.replace(
    'CSV_OUTPUT_C = Path(__file__).resolve().parent / "themata_C_catalogue.csv"',
    'CSV_OUTPUT_C = Path(__file__).resolve().parent / "themata_C_catalogue.csv"\nCSV_OUTPUT_D = Path(__file__).resolve().parent / "themata_D_catalogue.csv"'
)

# Add method tags
tags_insert = """    ("METH.GEOMETRY", "method", "Μέθοδοι", "Γεωμετρική μέθοδος", "Απάντηση με στοιχειώδη γεωμετρία ή γεωμετρική ερμηνεία."),
    ("METH.BY_PARTS", "method", "Μέθοδοι", "Ολοκλήρωση κατά παράγοντες", "Ρητή χρήση ολοκλήρωσης κατά παράγοντες."),
    ("METH.SUBSTITUTION", "method", "Μέθοδοι", "Αλλαγή μεταβλητής", "Ρητή χρήση αλλαγής μεταβλητής ή αντικατάστασης στο ολοκλήρωμα."),"""
code = code.replace('    ("METH.GEOMETRY", "method", "Μέθοδοι", "Γεωμετρική μέθοδος", "Απάντηση με στοιχειώδη γεωμετρία ή γεωμετρική ερμηνεία."),', tags_insert)

# Add method rules
rules_insert = """    ("METH.GEOMETRY", r"γεωμετρικ|στοιχειώδη γεωμετρία"),
    ("METH.BY_PARTS", r"κατά παράγοντες"),
    ("METH.SUBSTITUTION", r"αλλαγή μεταβλητής|αντικατάσταση"),"""
code = code.replace('    ("METH.GEOMETRY", r"γεωμετρικ|στοιχειώδη γεωμετρία"),', rules_insert)

# Include D in the loop
old_loop = "for source_file, level, csv_out in [(SOURCE_B, 'Β', CSV_OUTPUT_B), (SOURCE_C, 'Γ', CSV_OUTPUT_C)]:"
new_loop = "for source_file, level, csv_out in [(SOURCE_B, 'Β', CSV_OUTPUT_B), (SOURCE_C, 'Γ', CSV_OUTPUT_C), (SOURCE_D, 'Δ', CSV_OUTPUT_D)]:"
code = code.replace(old_loop, new_loop)

# Fix db_level translation
old_db_level = "db_level = 'B' if level == 'Β' else 'C'"
new_db_level = "db_level = 'B' if level == 'Β' else ('C' if level == 'Γ' else 'D')"
code = code.replace(old_db_level, new_db_level)

path.write_text(code, encoding='utf-8')
