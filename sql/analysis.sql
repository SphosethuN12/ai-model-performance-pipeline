-- 1. Check total benchmark records

SELECT
    COUNT(*) AS total_records
FROM benchmark_results;


-- 2. Compare average performance by organisation

SELECT
    organization,
    ROUND(AVG(score) * 100, 2) AS average_score,
    COUNT(*) AS total_models
FROM benchmark_results
GROUP BY organization
ORDER BY average_score DESC;


-- 3. Find the highest-scoring models

SELECT
    model_version,
    organization,
    benchmark,
    ROUND(score * 100, 2) AS score_percentage
FROM benchmark_results
ORDER BY score DESC
LIMIT 10;


-- 4. Compare performance across benchmarks

SELECT
    benchmark,
    ROUND(AVG(score) * 100, 2) AS average_score,
    COUNT(*) AS number_of_results
FROM benchmark_results
GROUP BY benchmark
ORDER BY average_score DESC;


-- 5. Compare organisations in each benchmark

SELECT
    benchmark,
    organization,
    ROUND(AVG(score) * 100, 2) AS average_score,
    COUNT(*) AS number_of_models
FROM benchmark_results
GROUP BY benchmark, organization
ORDER BY benchmark, average_score DESC