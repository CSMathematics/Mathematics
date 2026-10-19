-- Εντοπίζει τα "παραμελημένα" ζητούμενα, δηλαδή εκείνα που
-- εμφανίζονται σπάνια (σε λιγότερα από 5 θέματα) ή καθόλου.
-- Βοηθά τον καθηγητή να εμπλουτίσει το φυλλάδιο/βιβλίο του 
-- με ασκήσεις που καλύπτουν αυτά τα κενά της ύλης.
SELECT 
    tg.category AS κατηγορία,
    tg.label AS ζητούμενο,
    COUNT(DISTINCT th.theme_id) AS πλήθος_θεμάτων
FROM catalog_tags tg
LEFT JOIN catalog_tasks t ON tg.code = t.primary_tag_code
LEFT JOIN catalog_subquestions sq ON t.subquestion_id = sq.subquestion_id
LEFT JOIN catalog_themes th ON sq.theme_id = th.theme_id
WHERE tg.kind = 'outcome' AND tg.code <> 'REVIEW.MANUAL'
GROUP BY tg.code, tg.category, tg.label
HAVING πλήθος_θεμάτων < 5
ORDER BY πλήθος_θεμάτων ASC, κατηγορία;
