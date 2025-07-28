DROP TABLE IF EXISTS stage_cu_ft_transaction;

CREATE TABLE stage_cu_ft_transaction AS
SELECT * FROM cu_ft_transaction WHERE 0;