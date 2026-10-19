-- Αναλύει τον τρόπο "παρουσίασης" των δεδομένων του θέματος (source code).
-- Βοηθά τον καθηγητή να ελέγξει αν υπάρχει ποικιλία προσέγγισης. 
-- Π.χ., μήπως λείπουν τα προβλήματα μοντελοποίησης; Μήπως παραλείπονται
-- τα θέματα που δίνουν γραφική παράσταση αντί για ξερό τύπο;
SELECT 
    th.level AS επίπεδο,
    tg.label AS μορφή_δεδομένων,
    COUNT(th.theme_id) AS πλήθος_θεμάτων,
    ROUND(100.0 * COUNT(th.theme_id) / SUM(COUNT(th.theme_id)) OVER (PARTITION BY th.level), 1) AS ποσοστό_ανά_επίπεδο
FROM catalog_themes th
JOIN catalog_tags tg ON th.presentation_code = tg.code
GROUP BY th.level, tg.label
ORDER BY th.level, ποσοστό_ανά_επίπεδο DESC;
