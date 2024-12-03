-- query 0
-- search reports by an area name
SELECT
	r.*, a.name as area_name
FROM
	report AS r
	JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
	JOIN area AS a ON r_a.area_id = a.id
WHERE
	a.name = 'Central';

-- query 1
SELECT
	crime_id, COUNT(*) AS num_reports
FROM 
	report AS r 
	JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
WHERE
	r_c.category_code = 1 AND (time_occ BETWEEN '18:00:00' AND '22:00:00')
GROUP BY crime_id
ORDER BY num_reports DESC;

-- query 2
SELECT
	r.date_occ, COUNT(*) AS num_reports
FROM 
	report AS r 
	JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
WHERE 
	r_c.category_code = 1 AND crime_id = 813 AND (time_occ BETWEEN '10:00:00' AND '22:00:00')
GROUP BY r.date_occ
ORDER BY r.date_occ;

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
ORDER BY outer_query.area_id DESC;

-- query 4
SELECT 
	DATE_TRUNC('hour', r.time_occ) AS hours,
	COUNT(*) AS reports_per_hour
FROM 
	report AS r
	JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
WHERE 
	r.date_occ BETWEEN '2020-01-01' AND '2024-01-01'
GROUP BY 
	DATE_TRUNC('hour', r.time_occ)
ORDER BY hours;

-- query 5
-- Square is defined with 2 points
-- bottom-left point: x1, y1
-- top-right point: x2, y2
-- Example points (34.0, -118.4) and (34.1, -118.2) 
SELECT 
	r_c.crime_id, COUNT(*) AS num_crimes
FROM
	report_crime AS r_c 
	JOIN report AS r ON r_c.report_dr_no = r.dr_no
WHERE
	r_c.category_code = 1
	AND (r.latitude > 34.0 AND  r.latitude < 34.1)
	AND (r.longitude > -118.4 AND  r.longitude < -118.2)
GROUP BY
	r_c.crime_id
ORDER BY r_c.crime_id;

-- query 6
-- for areas
SELECT 
	a.name as area_name,
	DATE_TRUNC('day', r.date_rptd) AS days,
	COUNT(r_c.crime_id) AS num_crimes
FROM
	report AS r
	JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
	JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
	JOIN area AS a ON a.id = r_a.area_id
WHERE 
	r.date_rptd BETWEEN '2020-01-01' AND '2024-01-01'
GROUP BY 
	a.name, DATE_TRUNC('day', r.date_rptd)
ORDER BY num_crimes DESC
LIMIT 5;

-- for districts
SELECT 
	r_d.district_id,
	DATE_TRUNC('day', r.date_rptd) AS days,
	COUNT(r_c.crime_id) AS num_crimes
FROM
	report AS r
	JOIN report_district AS r_d ON r.dr_no = r_d.report_dr_no
	JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
WHERE 
	r.date_rptd BETWEEN '2020-01-01' AND '2024-01-01'
GROUP BY 
	r_d.district_id, DATE_TRUNC('day', r.date_rptd)
ORDER BY num_crimes DESC
LIMIT 5;

-- query 7 
WITH most_reported_area AS (
	SELECT
		r_a.area_id
	FROM
		report AS r
		JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
	WHERE
		r.date_rptd BETWEEN '2020-01-01' AND '2024-01-01'
	GROUP BY
		r_a.area_id
	ORDER BY COUNT(*) DESC
	LIMIT 1
)
SELECT
	DISTINCT ON (r_c1.crime_id, r_c2.crime_id)
	r_c1.crime_id as crime1, r_c2.crime_id as crime2
FROM
	report_crime AS r_c1, report_crime AS r_c2
	JOIN report_area AS r_a ON r_c2.report_dr_no = r_a.report_dr_no
WHERE
	r_c1.report_dr_no = r_c2.report_dr_no AND
	r_c1.crime_id < r_c2.crime_id AND
	r_a.area_id = (SELECT area_id FROM most_reported_area)
ORDER BY r_c1.crime_id, r_c2.crime_id;

-- query 8
SELECT 
	crime1
FROM
(
	SELECT
		DISTINCT ON (r_c1.crime_id, r_c2.crime_id)
		r_c1.crime_id AS crime1, r_c2.crime_id AS crime2,
		COUNT(*) AS num_crimes
	FROM
		report_crime AS r_c1, report_crime AS r_c2
	WHERE
		r_c1.report_dr_no = r_c2.report_dr_no AND
		r_c1.crime_id < r_c2.crime_id
		AND r_c2.crime_id = 998
	GROUP BY r_c1.crime_id, r_c2.crime_id
)
ORDER BY num_crimes DESC
OFFSET 1
LIMIT 1;

-- query 9
WITH weapons_per_age_group AS (
	SELECT 
		WIDTH_BUCKET(r.victim_age, 0, 100, 20) AS age_group,
		r_w.weapon_id,
		COUNT(*) AS num_weapons
	FROM
		report AS r
		JOIN report_weapon r_w ON r.dr_no = r_w.report_dr_no
	WHERE
		victim_age >= 0
	GROUP BY
		WIDTH_BUCKET(r.victim_age, 0, 100, 20), r_w.weapon_id
	ORDER BY
		WIDTH_BUCKET(r.victim_age, 0, 100, 20), num_weapons DESC
)


SELECT 
	CONCAT((outer_query.age_group - 1) * 5, ' <= x < ', outer_query.age_group * 5) AS age_group,
	outer_query.weapon_id,
	outer_query.num_weapons
FROM ( 
	SELECT * FROM weapons_per_age_group
) AS outer_query
JOIN (
	SELECT 
		age_group,
		MAX(num_weapons) AS max_num_weapons
	FROM (
		SELECT * FROM weapons_per_age_group
	)
	GROUP BY age_group
) AS inner_query
ON outer_query.age_group = inner_query.age_group 
   AND outer_query.num_weapons = inner_query.max_num_weapons
ORDER BY outer_query.age_group;

-- query 10

-- for areas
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

-- for districts
SELECT 
	district_id, MAX(no_crime) AS diff_without_crime
FROM (
	SELECT
		district_id,
		LEAD(date_time) OVER (PARTITION BY district_id ORDER BY date_time) - date_time AS no_crime
	FROM (
		SELECT
			r_d.district_id,
			(r.date_occ + r.time_occ) AS date_time
		FROM
			report as r
			JOIN report_district as r_d ON r.dr_no = r_d.report_dr_no
			JOIN report_crime as r_c ON r.dr_no = r_c.report_dr_no
		WHERE
			r_c.crime_id = 510
	)
)
GROUP BY district_id
HAVING COUNT(*)>1
ORDER BY diff_without_CRIME desc
LIMIT 1;


-- query 11
SELECT 
	a.name AS area_name, r.date_occ
FROM
	report as r
	JOIN report_area r_a ON r.dr_no = r_a.report_dr_no
	JOIN report_crime r_c ON r.dr_no = r_c.report_dr_no
	JOIN crime c ON r_c.crime_id = c.id
	JOIN area a ON r_a.area_id = a.id
WHERE
	c.description = 'CHILD ANNOYING (17YRS & UNDER)'
GROUP BY
	a.name, r.date_occ
HAVING
	COUNT(*) > 1
INTERSECT
SELECT
	a.name AS area_name, r.date_occ
FROM
	report r
	JOIN report_area r_a ON r.dr_no = r_a.report_dr_no
	JOIN report_crime r_c ON r.dr_no = r_c.report_dr_no
	JOIN crime c ON r_c.crime_id = c.id
	JOIN area a ON r_a.area_id = a.id
WHERE
	c.description = 'THEFT OF IDENTITY'
GROUP BY
	a.name, r.date_occ
HAVING 
	COUNT(*) > 1;


-- query 12
SELECT
	r_c.crime_id, r_w.weapon_id, r.date_rptd, COUNT(DISTINCT r_a.area_id) AS num_reports_per_diff_area
	FROM report r
	JOIN report_area r_a ON r.dr_no = r_a.report_dr_no
	JOIN report_weapon r_w ON r.dr_no = r_w.report_dr_no
	JOIN report_crime r_c ON r.dr_no = r_c.report_dr_no
WHERE
	r.time_occ BETWEEN '10:00:00' AND '22:00:00'
GROUP BY
	r_c.crime_id, r_w.weapon_id, r.date_rptd
HAVING
	COUNT(DISTINCT r_a.area_id) > 1;


-- query 13 - TODO
SELECT 
    dr_no,
    date_occ,
    area_name,
    weapon_description,
    crime_description
FROM (
    SELECT 
        r.dr_no,
        r.date_occ,
        a.name AS area_name,
        w.description AS weapon_description,
        c.description AS crime_description,
        COUNT(*) OVER (PARTITION BY r.date_occ, r_a.area_id, r_w.weapon_id, r_c.crime_id) AS num_reports
    FROM 
        report r
        JOIN report_area r_a ON r.dr_no = r_a.report_dr_no
        JOIN report_weapon r_w ON r.dr_no = r_w.report_dr_no
        JOIN weapon w ON r_w.weapon_id = w.id
        JOIN report_crime r_c ON r.dr_no = r_c.report_dr_no
        JOIN crime c ON r_c.crime_id = c.id
        JOIN area a ON r_a.area_id = a.id
    WHERE 
        r.date_occ BETWEEN '2020-01-01' AND '2024-01-01'
)
WHERE 
    num_reports = 8;

-- DROP SCHEMA public CASCADE;
-- CREATE SCHEMA public;
