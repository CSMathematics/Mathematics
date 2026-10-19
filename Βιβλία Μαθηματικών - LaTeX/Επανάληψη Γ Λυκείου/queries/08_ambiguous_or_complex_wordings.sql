-- Εντοπίζει τα θέματα που απαιτούν χειροκίνητη ταξινόμηση (REVIEW.MANUAL).
-- Συχνά, τα ερωτήματα που δεν "πιάνει" εύκολα ο parser έχουν 
-- ασυνήθιστη, πολύπλοκη, ή διφορούμενη διατύπωση. 
-- Αν μπερδεύουν το σύστημα, ίσως μπερδεύουν και τους μαθητές, 
-- οπότε αποτελούν πρώτης τάξεως υλικό για αναδιατύπωση/βελτίωση.
SELECT 
    th.theme_id AS κωδικός_θέματος,
    sq.ordinal AS υποερώτημα,
    sq.tex AS κείμενο_ερωτήματος
FROM catalog_tasks t
JOIN catalog_subquestions sq ON t.subquestion_id = sq.subquestion_id
JOIN catalog_themes th ON sq.theme_id = th.theme_id
WHERE t.classification_status = 'needs-review' OR t.primary_tag_code = 'REVIEW.MANUAL'
ORDER BY th.level, th.number, sq.ordinal;
