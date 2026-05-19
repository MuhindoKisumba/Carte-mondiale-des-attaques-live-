SELECT country, latitude, longitude, attack_type, risk_score
FROM soc_events
WHERE alert = 1
ORDER BY created_at DESC
LIMIT 100;