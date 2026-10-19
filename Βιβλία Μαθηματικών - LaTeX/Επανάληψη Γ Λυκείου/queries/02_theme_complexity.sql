-- Βρίσκει πόσα υποερωτήματα (subquestions) και συνολικά ζητούμενα (tasks) 
-- έχει κατά μέσο όρο κάθε θέμα ανά κατηγορία (Β ή Γ), καθώς και το μέγιστο πλήθος. 
SELECT 
    th.level AS επίπεδο,
    COUNT(DISTINCT th.theme_id) AS πλήθος_θεμάτων,
    ROUND(AVG(sub_counts.cnt), 2) AS μέσος_όρος_υποερωτημάτων,
    MAX(sub_counts.cnt) AS μέγιστο_πλήθος_υποερωτημάτων,
    ROUND(AVG(task_counts.cnt), 2) AS μέσος_όρος_ζητουμένων,
    MAX(task_counts.cnt) AS μέγιστο_πλήθος_ζητουμένων
FROM catalog_themes th
JOIN (
    SELECT theme_id, COUNT(*) as cnt 
    FROM catalog_subquestions 
    GROUP BY theme_id
) sub_counts ON th.theme_id = sub_counts.theme_id
JOIN (
    SELECT sq.theme_id, COUNT(t.task_id) as cnt 
    FROM catalog_tasks t
    JOIN catalog_subquestions sq ON t.subquestion_id = sq.subquestion_id
    GROUP BY sq.theme_id
) task_counts ON th.theme_id = task_counts.theme_id
GROUP BY th.level;
