-- query 1
select
	crime_id, count(*) as num_reports
from 
	report as r 
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
	
WHERE
	r_c.category_code = 1 and (time_occ BETWEEN '18:00:00' AND '22:00:00')
group by crime_id
order by num_reports desc

-- query 2
select
	r.date_occ, count(*) as num_reports
from 
	report as r 
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
where 
	r_c.category_code = 1 and crime_id=813 and (time_occ BETWEEN '10:00:00' AND '22:00:00')
group by r.date_occ
order by r.date_occ;


-- query 3
SELECT 
    outer_query.area_id,
    outer_query.crime_id,
    outer_query.num_crimes
FROM (
    SELECT 
        r_a.area_id,
        r_c.crime_id,
        COUNT(*) AS num_crimes
    FROM 
        report AS r
        JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
        JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
	WHERE
		r.date_occ = '2020-01-01 00:00:00'
    GROUP BY 
        r_a.area_id, r_c.crime_id
) AS outer_query
JOIN (
    SELECT 
        area_id,
        MAX(num_crimes) AS max_crimes
    FROM (
        SELECT 
            r_a.area_id,
            r_c.crime_id,
            COUNT(*) AS num_crimes
        FROM 
            report AS r
            JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
            JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
		WHERE
			r.date_occ = '2020-01-01 00:00:00'
        GROUP BY 
            r_a.area_id, r_c.crime_id
    )
    GROUP BY area_id
) AS inner_query
ON outer_query.area_id = inner_query.area_id 
   AND outer_query.num_crimes = inner_query.max_crimes
order by outer_query.area_id desc


-- query 4


-- DROP SCHEMA public CASCADE;
-- CREATE SCHEMA public;
