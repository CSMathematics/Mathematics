-- Αναδεικνύει τις κατηγορίες και τα ζητούμενα που είναι τελείως αποκλειστικά
-- για το Θέμα Γ (δηλαδή εμφανίζονται στο Γ, αλλά ποτέ στο Β).
SELECT
  tg.category AS κατηγορία,
  tg.label AS ζητούμενο,
  COUNT(DISTINCT CASE WHEN th.level = 'C' THEN th.theme_id END) AS εμφάνιση_στο_Γ
FROM catalog_tasks AS t
JOIN catalog_tags AS tg ON tg.code = t.primary_tag_code
JOIN catalog_subquestions AS sq ON sq.subquestion_id = t.subquestion_id
JOIN catalog_themes AS th ON th.theme_id = sq.theme_id
WHERE tg.kind = 'outcome'
GROUP BY tg.code, tg.category, tg.label
HAVING εμφάνιση_στο_Γ > 0 AND COUNT(DISTINCT CASE WHEN th.level = 'B' THEN th.theme_id END) = 0
ORDER BY εμφάνιση_στο_Γ DESC;
