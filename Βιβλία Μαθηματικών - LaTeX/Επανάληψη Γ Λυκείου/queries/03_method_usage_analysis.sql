-- Εμφανίζει ποιες μέθοδοι (π.χ. Bolzano, De L'Hospital, Σχήμα) χρησιμοποιούνται
-- πιο συχνά και σε ποια συγκεκριμένα ζητούμενα τείνουν να εφαρμόζονται.
SELECT
    method_tg.label AS μέθοδος,
    outcome_tg.label AS κύριο_ζητούμενο,
    COUNT(DISTINCT t.task_id) AS πλήθος_εμφανίσεων
FROM catalog_tasks t
JOIN catalog_task_tags ttt_method ON t.task_id = ttt_method.task_id AND ttt_method.role = 'method'
JOIN catalog_tags method_tg ON ttt_method.tag_code = method_tg.code
JOIN catalog_tags outcome_tg ON t.primary_tag_code = outcome_tg.code
GROUP BY method_tg.label, outcome_tg.label
ORDER BY πλήθος_εμφανίσεων DESC;
