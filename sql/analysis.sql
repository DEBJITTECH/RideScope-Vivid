SELECT count(*) requests, count(*) FILTER (WHERE status='Completed') completed,
sum(fare) FILTER (WHERE status='Completed') completed_value,
round(sum(km) FILTER (WHERE status='Completed'),2) distance_km,
count(DISTINCT rider) FILTER (WHERE status='Completed') active_riders
FROM rides;

SELECT status,count(*) requests,sum(fare) recorded_value FROM rides GROUP BY status ORDER BY requests DESC;

SELECT vehicle,count(*) requests,count(*) FILTER (WHERE status='Completed') completed,
round(100.0*count(*) FILTER (WHERE status='Completed')/count(*),2) completion_pct,
sum(fare) FILTER (WHERE status='Completed') completed_value FROM rides GROUP BY vehicle ORDER BY completed_value DESC;

SELECT month,count(*) requests,count(*) FILTER (WHERE status='Completed') completed,
sum(fare) FILTER (WHERE status='Completed') completed_value FROM rides GROUP BY month ORDER BY month;

SELECT status,reason,count(*) requests FROM rides WHERE reason IS NOT NULL GROUP BY status,reason ORDER BY requests DESC;

SELECT hour,count(*) requests FROM rides GROUP BY hour ORDER BY requests DESC;

WITH freq AS (SELECT rider,count(*) trips FROM rides WHERE status='Completed' GROUP BY rider)
SELECT CASE WHEN trips=1 THEN '1' WHEN trips=2 THEN '2' ELSE '3+' END frequency,count(*) people FROM freq GROUP BY 1 ORDER BY 1;

SELECT payment,count(*) trips,sum(fare) completed_value FROM rides WHERE status='Completed' GROUP BY payment ORDER BY completed_value DESC;

SELECT pickup,count(*) requests FROM rides GROUP BY pickup ORDER BY requests DESC LIMIT 10;
