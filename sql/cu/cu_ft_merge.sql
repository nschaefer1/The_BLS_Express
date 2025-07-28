UPDATE cu_ft_transaction
SET val = (
    SELECT val FROM stage_cu_ft_transaction s
    WHERE s.series_id = cu_ft_transaction.series_id
      AND s.yr = cu_ft_transaction.yr
      AND s.mnth = cu_ft_transaction.mnth
)
WHERE EXISTS (
    SELECT 1 FROM stage_cu_ft_transaction s
    WHERE s.series_id = cu_ft_transaction.series_id
      AND s.yr = cu_ft_transaction.yr
      AND s.mnth = cu_ft_transaction.mnth
);

-- 2. Insert new rows that didn't exist yet:
INSERT INTO cu_ft_transaction (series_id, yr, mnth, val)
SELECT series_id, yr, mnth, val FROM stage_cu_ft_transaction s
WHERE NOT EXISTS (
    SELECT 1 FROM cu_ft_transaction c
    WHERE c.series_id = s.series_id
      AND c.yr = s.yr
      AND c.mnth = s.mnth
);

drop table stage_cu_ft_transaction; -- kill stage

