-- Δείχνει με τι ζητούμενο ΞΕΚΙΝΑΝΕ συνήθως τα θέματα (το 1ο ζητούμενο του 1ου ερωτήματος). 
-- Βοηθά τον καθηγητή να αποφύγει την "προβλεψιμότητα". 
-- Π.χ. αν το 80% των θεμάτων ξεκινάει ζητώντας "Πεδίο ορισμού", 
-- ίσως πρέπει να προστεθούν θέματα με διαφορετική "είσοδο" / αφετηρία.
SELECT 
    th.level AS επίπεδο,
    tg.label AS πρώτο_ζητούμενο,
    COUNT(th.theme_id) AS πλήθος_θεμάτων,
    ROUND(100.0 * COUNT(th.theme_id) / SUM(COUNT(th.theme_id)) OVER (PARTITION BY th.level), 1) AS ποσοστό_ανά_επίπεδο
FROM catalog_themes th
JOIN catalog_subquestions sq ON th.theme_id = sq.theme_id AND sq.ordinal = 1
JOIN catalog_tasks t ON sq.subquestion_id = t.subquestion_id AND t.ordinal = 1
JOIN catalog_tags tg ON t.primary_tag_code = tg.code
GROUP BY th.level, tg.label
ORDER BY th.level, πλήθος_θεμάτων DESC;
