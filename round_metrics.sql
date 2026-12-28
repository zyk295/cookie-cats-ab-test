SELECT
    version,
    AVG(sum_gamerounds) AS mean_rounds,
    MEDIAN(sum_gamerounds) AS median_rounds,
    MAX(sum_gamerounds) AS max_rounds,
    MIN(sum_gamerounds) AS min_rounds
FROM df
GROUP BY version
ORDER BY version;
