WITH demand AS (
 SELECT owner_team, SUM(expected_work_hours) AS demand_h
 FROM open_work_items GROUP BY 1
), capacity AS (
 SELECT owner_team, SUM(available_hours) AS capacity_h
 FROM team_capacity GROUP BY 1
)
SELECT d.owner_team,demand_h,capacity_h,demand_h/NULLIF(capacity_h,0) AS capacity_stress
FROM demand d JOIN capacity c USING(owner_team)
ORDER BY capacity_stress DESC;
