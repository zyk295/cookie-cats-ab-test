SELECT
    version,
    COUNT(DISTINCT userid) AS n_players,
    COUNT(*) AS n_rows,
    AVG(CAST(retention_1 AS INTEGER)) AS day1_rate,
    AVG(CAST(retention_7 AS INTEGER)) AS day7_rate,
    SUM(CAST(retention_1 AS INTEGER)) AS day1_number,
    SUM(CAST(retention_7 AS INTEGER)) AS day7_number
FROM df
GROUP BY version
ORDER BY version;
