-- KarzSach v2 — Bharat APR Fairness Data Lake DDL & Aggregation Queries (Amazon Athena, ap-southeast-2)
-- Privacy & Statistical Guardrails:
--   1. Zero PII stored in S3 JSON lines.
--   2. Strictly filters out demo/test audits (demo_flag = false).
--   3. Suppresses any category/lender cell with count < 5 (HAVING COUNT(*) >= 5).

CREATE DATABASE IF NOT EXISTS karzsach_lake
COMMENT 'Anonymized retail credit APR and RBI KFS compliance lake (ap-southeast-2)';

CREATE EXTERNAL TABLE IF NOT EXISTS karzsach_lake.anonymized_audits (
  audit_id string,
  created_at string,
  audit_mode string,
  category string,
  lender_name string,
  lender_tier string,
  rate_type string,
  advertised_rate_pct double,
  true_effective_apr_pct double,
  apr_gap_pct double,
  hidden_rupee_cost double,
  verdict_level string,
  kfs_violation_count int,
  prepayment_status string,
  demo_flag boolean
)
PARTITIONED BY (dt string)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
WITH SERDEPROPERTIES ('ignore.malformed.json' = 'true')
LOCATION 's3://${DataLakeBucketName}/audits/'
TBLPROPERTIES ('has_encrypted_data' = 'true');

-- Discover newly exported partitions (populated by Audits DynamoDB Stream -> S3)
MSCK REPAIR TABLE karzsach_lake.anonymized_audits;

-- Query 1: Bharat APR Fairness Index by Credit Category (n >= 5 suppression, demo_flag excluded)
SELECT
  category,
  COUNT(*) AS audit_count,
  ROUND(approx_percentile(true_effective_apr_pct, 0.5), 2) AS median_true_apr_pct,
  ROUND(AVG(apr_gap_pct), 2) AS mean_apr_gap_pct,
  ROUND(100.0 * SUM(CASE WHEN verdict_level = 'HIGH_TRAP' THEN 1 ELSE 0 END) / COUNT(*), 2) AS high_trap_share_pct,
  ROUND(100.0 * SUM(CASE WHEN kfs_violation_count > 0 THEN 1 ELSE 0 END) / COUNT(*), 2) AS kfs_violation_rate_pct
FROM karzsach_lake.anonymized_audits
WHERE demo_flag = false
GROUP BY category
HAVING COUNT(*) >= 5
ORDER BY median_true_apr_pct DESC;

-- Query 2: Overall Market Summary (only emitted when total n >= 5)
SELECT
  COUNT(*) AS total_non_demo_audits,
  ROUND(approx_percentile(true_effective_apr_pct, 0.5), 2) AS median_true_apr_pct,
  ROUND(AVG(apr_gap_pct), 2) AS mean_apr_gap_pct,
  ROUND(100.0 * SUM(CASE WHEN verdict_level = 'HIGH_TRAP' THEN 1 ELSE 0 END) / COUNT(*), 2) AS high_trap_share_pct,
  ROUND(100.0 * SUM(CASE WHEN kfs_violation_count > 0 THEN 1 ELSE 0 END) / COUNT(*), 2) AS kfs_violation_rate_pct
FROM karzsach_lake.anonymized_audits
WHERE demo_flag = false
HAVING COUNT(*) >= 5;

-- Query 3: Fixed vs Floating Prepayment-Trap Breakdown (post Jan 1, 2026 rules)
SELECT
  rate_type,
  prepayment_status,
  COUNT(*) AS audit_count,
  ROUND(AVG(hidden_rupee_cost), 2) AS avg_hidden_rupee_cost
FROM karzsach_lake.anonymized_audits
WHERE demo_flag = false
GROUP BY rate_type, prepayment_status
HAVING COUNT(*) >= 5
ORDER BY audit_count DESC;
