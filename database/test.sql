



WITH crime_times AS (
    SELECT
        ra.area_id,
        (r.date_occ + r.time_occ) AS crime_date
    FROM
        report r
    JOIN
        report_area ra ON r.dr_no = ra.report_dr_no
)
,
gaps AS (
    SELECT
        area_id,
        crime_date AS start_time,
        LEAD(crime_date) OVER (PARTITION BY area_id ORDER BY crime_date) AS end_time,
        LEAD(crime_date) OVER (PARTITION BY area_id ORDER BY crime_date) - crime_date AS gap
    FROM
        crime_times
)
SELECT
    area_id,
    start_time,
    end_time,
    gap
FROM
    gaps
order by area_id, gap desc;

