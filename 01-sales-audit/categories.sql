SELECT category,
       SUM(CASE WHEN branch = 'A' THEN amount4 ELSE 0 END) / 10000.0 AS sales_a,
       SUM(CASE WHEN branch = 'C' THEN amount4 ELSE 0 END) / 10000.0 AS sales_c,
       SUM(CASE WHEN branch = 'C' THEN amount4 ELSE -amount4 END) / 10000.0 AS gap
FROM receipts
WHERE branch IN ('A', 'C')
GROUP BY category
ORDER BY gap DESC
