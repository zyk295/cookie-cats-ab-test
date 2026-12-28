WITH per_player AS (
    SELECT
        userid,
        COUNT(*) AS n_rows,
        COUNT(DISTINCT version) AS n_versions
    FROM df
    WHERE userid IS NOT NULL
    GROUP BY userid
)
SELECT
    COUNT(*) FILTER (
        WHERE userid IS NULL
           OR version IS NULL
           OR sum_gamerounds IS NULL
           OR retention_1 IS NULL
           OR retention_7 IS NULL
    ) AS rows_with_nulls,

    (SELECT COUNT(*) FROM per_player
     WHERE n_rows > 1) AS repeated_ids,

    (SELECT COUNT(*) FROM per_player
     WHERE n_versions > 1) AS cross_version_ids,

    COUNT(*) FILTER (
        WHERE version NOT IN ('gate_30', 'gate_40')
    ) AS invalid_versions,

    COUNT(*) FILTER (
        WHERE LOWER(CAST(retention_1 AS VARCHAR))
        NOT IN ('true', 'false')
    ) AS invalid_d1,

    COUNT(*) FILTER (
        WHERE LOWER(CAST(retention_7 AS VARCHAR))
        NOT IN ('true', 'false')
    ) AS invalid_d7,

    COUNT(*) FILTER (
        WHERE sum_gamerounds < 0
    ) AS negative_rounds
FROM df;
