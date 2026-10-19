-- Εξετάζει τη συχνότητα εμφάνισης κάθε ζητούμενου, διαχωρίζοντας 
-- πόσες φορές εμφανίζεται στα Θέματα Β και πόσες στα Θέματα Γ.
SELECT
  tg.category AS κατηγορία,
  tg.label AS ζητούμενο,
  COUNT(
    DISTINCT CASE
      WHEN th.level = 'B' THEN th.theme_id
    END
  ) AS πλήθος_στο_Β,
  COUNT(
    DISTINCT CASE
      WHEN th.level = 'C' THEN th.theme_id
    END
  ) AS πλήθος_στο_Γ,
  COUNT(
    DISTINCT CASE
      WHEN th.level = 'D' THEN th.theme_id
    END
  ) AS πλήθος_στο_Β,
  COUNT(DISTINCT th.theme_id) AS συνολικό_πλήθος_θεμάτων
FROM
  catalog_tasks AS t
  JOIN catalog_tags AS tg ON tg.code = t.primary_tag_code
  JOIN catalog_subquestions AS sq ON sq.subquestion_id = t.subquestion_id
  JOIN catalog_themes AS th ON th.theme_id = sq.theme_id
WHERE
  tg.kind = 'outcome'
  AND tg.code <> 'REVIEW.MANUAL'
GROUP BY
  tg.code,
  tg.category,
  tg.label
ORDER BY
  συνολικό_πλήθος_θεμάτων DESC,
  κατηγορία,
  ζητούμενο;