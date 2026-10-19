# Βάση ζητουμένων Θεμάτων Β

Η βάση δημιουργείται από το `themata_B.tex` με:

```bash
python3 database/build_themata_b_database.py
```

Το πρόγραμμα δεν αλλάζει το αρχείο TeX. Ανανεώνει μόνο τους πίνακες `catalog_*` του `Themata.db`, άρα δεν επηρεάζει τους προϋπάρχοντες πίνακες της βάσης.

## Δομή

- `catalog_themes`: ένα Θέμα Β (`B001` έως `B120`) και ολόκληρη η αρχική εκφώνηση.
- `catalog_subquestions`: κάθε αρχικό `\item`, με ακριβές εύρος γραμμών στο TeX.
- `catalog_tasks`: ένα ατομικό ζητούμενο ανά κύρια ετικέτα. Έτσι το Β1.1 γίνεται χωριστές εγγραφές για μονοτονία, ακρότατα και σύνολο τιμών.
- `catalog_tags`: ελεγχόμενο λεξιλόγιο για ζητούμενα, μεθόδους και μορφή πηγής.
- `catalog_task_tags`: η σύνδεση ενός ζητουμένου με κύρια, γενικότερη (`secondary`) και μεθοδολογική ετικέτα. Για παράδειγμα, η «εφαπτομένη παράλληλη» έχει κύρια ετικέτα `DER.TANGENT_PARALLEL` και δευτερεύουσα `DER.TANGENT`.

Οι εγγραφές έχουν `classification_status = 'draft-auto'`: είναι το πρώτο, επαναλήψιμο πέρασμα με κανόνες πάνω στη διατύπωση. Η ετικέτα `REVIEW.MANUAL` σημαίνει ότι δεν αναγνωρίστηκε με ασφάλεια κύριο ζητούμενο και απαιτεί ανθρώπινη ταξινόμηση.

## Ενδεικτικά ερωτήματα SQL

```sql
-- Όλα τα ζητούμενα μονοτονίας
SELECT t.task_id, q.tex
FROM catalog_tasks t
JOIN catalog_subquestions q USING (subquestion_id)
WHERE primary_tag_code = 'DER.MONOTONICITY';

-- Θέματα που συνδυάζουν μονοτονία και εμβαδόν
SELECT DISTINCT q1.theme_id
FROM catalog_task_tags tt1
JOIN catalog_tasks t1 ON t1.task_id = tt1.task_id
JOIN catalog_subquestions q1 ON q1.subquestion_id = t1.subquestion_id
JOIN catalog_subquestions q2 ON q2.theme_id = q1.theme_id
JOIN catalog_tasks t2 ON t2.subquestion_id = q2.subquestion_id
JOIN catalog_task_tags tt2 ON tt2.task_id = t2.task_id
WHERE tt1.tag_code = 'DER.MONOTONICITY'
  AND tt2.tag_code = 'INT.AREA';

-- Όσα ζητούμενα ζητούν ρητά Bolzano
SELECT t.task_id, q.tex
FROM catalog_tasks t
JOIN catalog_task_tags tt USING (task_id)
JOIN catalog_subquestions q USING (subquestion_id)
WHERE tt.tag_code = 'METH.BOLZANO';


-- Πλήθος θεμάτων ανά ζητούμενο
SELECT
  tg.category AS κατηγορία,
  tg.label AS ζητούμενο,
  COUNT(DISTINCT sq.theme_id) AS πλήθος_θεμάτων
FROM catalog_task_tags AS tt
JOIN catalog_tags AS tg ON tg.code = tt.tag_code
JOIN catalog_tasks AS t ON t.task_id = tt.task_id
JOIN catalog_subquestions AS sq ON sq.subquestion_id = t.subquestion_id
WHERE tg.kind = 'outcome'
  AND tg.code <> 'REVIEW.MANUAL'
GROUP BY tg.code, tg.category, tg.label
ORDER BY πλήθος_θεμάτων DESC, κατηγορία, ζητούμενο;
```

Το `themata_B_catalogue.csv` είναι η επίπεδη έκδοση των ατομικών ζητουμένων για άνοιγμα σε υπολογιστικό φύλλο.
