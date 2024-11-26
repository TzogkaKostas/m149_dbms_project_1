SELECT 
	area_id, MAX(no_crime) AS diff_without_crime
FROM (
	SELECT
		area_id,
		LEAD(date_time) OVER (PARTITION BY area_id ORDER BY date_time) - date_time AS no_crime
	FROM (
		SELECT
			r_a.area_id,
			(r.date_occ + r.time_occ) AS date_time
		FROM
			report as r
			JOIN report_area as r_a ON r.dr_no = r_a.report_dr_no
			JOIN report_crime as r_c ON r.dr_no = r_c.report_dr_no
		WHERE
			r_c.crime_id = 510
	)
)
GROUP BY area_id
HAVING COUNT(*)>1
ORDER BY diff_without_crime desc
LIMIT 1;