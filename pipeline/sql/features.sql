DROP TABLE IF EXISTS features;
CREATE TABLE features AS
SELECT * FROM ( SELECT tx_id, step, type, amount, is_fraud, is_flagged_fraud,
COUNT(*) OVER w_all AS dest_prev_count,
SUM(amount) OVER w_all AS dest_prev_sum,
COUNT(*) OVER w_24h AS dest_count_24h,
MAX(step) OVER w_all AS dest_last_step
FROM transactions
WINDOW w_all AS (PARTITION BY name_dest ORDER BY step
RANGE BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),
w_24h AS (PARTITION BY name_dest ORDER BY step
RANGE BETWEEN 24 PRECEDING AND 1 PRECEDING)
) t
WHERE type IN ('TRANSFER', 'CASH_OUT');