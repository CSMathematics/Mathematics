-- Εντοπίζει τα "υπερφορτωμένα" θέματα. 
-- Θέματα με πάρα πολλά ατομικά ζητούμενα (π.χ. πάνω από 8-10) 
-- ίσως είναι πολύ κουραστικά για τους μαθητές, χάνουν τον διδακτικό 
-- τους στόχο και ενδεχομένως χρειάζονται σπάσιμο σε μικρότερα θέματα.
SELECT 
    th.theme_id AS κωδικός_θέματος,
    th.level AS επίπεδο,
    COUNT(DISTINCT sq.subquestion_id) AS πλήθος_υποερωτημάτων,
    COUNT(t.task_id) AS πλήθος_ατομικών_ζητουμένων
FROM catalog_themes th
JOIN catalog_subquestions sq ON th.theme_id = sq.theme_id
JOIN catalog_tasks t ON sq.subquestion_id = t.subquestion_id
GROUP BY th.theme_id, th.level
HAVING πλήθος_ατομικών_ζητουμένων >= 8
ORDER BY πλήθος_ατομικών_ζητουμένων DESC, πλήθος_υποερωτημάτων DESC;
