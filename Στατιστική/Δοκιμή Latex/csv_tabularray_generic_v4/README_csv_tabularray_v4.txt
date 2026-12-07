CSV + tabularray — έκδοση v4 (Lua backend)

Αυτή η έκδοση αφαιρεί το datatool και διαβάζει το CSV με Lua, για να αποφευχθούν τα σφάλματα του \\DTLforeach που εμφανίστηκαν σε ορισμένες εγκαταστάσεις.

ΑΠΑΙΤΗΣΗ: μεταγλώττιση με LuaLaTeX. Δεν λειτουργεί με pdfLaTeX. Η συνήθης εγκατάσταση TeX Live/MiKTeX πρέπει να έχει τα packages luacode, tabularray, fontspec, polyglossia και siunitx.

Αρχεία:
- csv_tabularray_generic_v4.tex: πλήρες template
- general_csv_test.csv: δείγμα με Country, Year, Rice Production, Population
- products_test.csv: δεύτερο δείγμα με διαφορετικό schema
- csv_tabularray_generic_v4.pdf: PDF από επιτυχημένη μεταγλώττιση

Παραδείγματα:

\CSVTable{general_csv_test.csv}{lcr}{Country,Year,{Rice Production}}{}

\CSVTable{general_csv_test.csv}{lrr}{{Country},{Rice Production},{Population}}{\CSVRequireEquals{Country}{Greece}}

\CSVCount{general_csv_test.csv}{\CSVRequireEquals{Country}{Greece}}
\CSVSum{general_csv_test.csv}{Rice Production}{\CSVRequireEquals{Country}{Greece}}
\CSVMean{general_csv_test.csv}{Rice Production}{\CSVRequireNumber{Year}{>=}{2017}}
\CSVPercentOf{general_csv_test.csv}{Rice Production}{Population}{\CSVRequireEquals{Country}{Greece}}

Διαφορετικό αρχείο στον ίδιο πίνακα:

\CSVTable{products_test.csv}{lrr}{{Product},{Price per Unit},{Quantity}}{\CSVRequireNumber{Quantity}{>=}{20}}

Φίλτρα γραμμών:
- \CSVRequireEquals{στήλη}{τιμή}
- \CSVRequireNotEquals{στήλη}{τιμή}
- \CSVRequireNumber{στήλη}{>=}{αριθμός}

Οι πολλαπλές συνθήκες συνδυάζονται με AND. Ονόματα στηλών αναζητούνται χωρίς διάκριση κεφαλαίων/πεζών και χωρίς να λαμβάνονται υπόψη τα κενά. Αντί για όνομα μπορεί να δοθεί αριθμός στήλης.

Επιλογές φόρτωσης:
- \CSVTable[separator={;}]{...} για delimiter ;
- \CSVTable[tab]{...} για TSV
- \CSVTable[noheader]{...} για CSV χωρίς κεφαλίδα (σε αυτή την περίπτωση επιλέξτε στήλες με αριθμούς)

Ο parser υποστηρίζει quoted fields, separators μέσα σε εισαγωγικά, escaped double quotes ("") και multiline quoted cells. Σε CSV με separator κόμμα, οι αριθμοί πρέπει να χρησιμοποιούν τελεία ως δεκαδικό διαχωριστικό. Σε CSV με separator ; υποστηρίζεται και δεκαδικό κόμμα.

Για χρήση: κρατήστε τα .tex και CSV στον ίδιο φάκελο και μεταγλωττίστε το csv_tabularray_generic_v4.tex με LuaLaTeX.
