-- Αναζητά ποια ζητούμενα (tags) εμφανίζονται συχνά μαζί ΜΕΣΑ ΣΤΟ ΙΔΙΟ ΘΕΜΑ.
-- Βοηθά να εντοπίσουμε 'μοτίβα' (π.χ. Μονοτονία + Ακρότατα συνήθως πάνε πακέτο).
SELECT 
    tg1.label AS ζητούμενο_1, 
    tg2.label AS ζητούμενο_2, 
    COUNT(DISTINCT sq1.theme_id) AS κοινές_εμφανίσεις
FROM catalog_tasks t1
JOIN catalog_subquestions sq1 ON t1.subquestion_id = sq1.subquestion_id
JOIN catalog_tags tg1 ON t1.primary_tag_code = tg1.code
JOIN catalog_tasks t2 ON sq1.theme_id = (SELECT theme_id FROM catalog_subquestions WHERE subquestion_id = t2.subquestion_id)
JOIN catalog_tags tg2 ON t2.primary_tag_code = tg2.code
WHERE t1.primary_tag_code < t2.primary_tag_code -- Αποφυγή διπλότυπων (Α-Β και Β-Α)
  AND tg1.kind = 'outcome' AND tg2.kind = 'outcome'
  AND tg1.code <> 'REVIEW.MANUAL' AND tg2.code <> 'REVIEW.MANUAL'
GROUP BY tg1.code, tg2.code
HAVING κοινές_εμφανίσεις > 10
ORDER BY κοινές_εμφανίσεις DESC;
