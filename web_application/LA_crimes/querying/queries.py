from django.db import connection

def execute_query(query_id, params):
    print("query_id", query_id)
    columns = []
    with connection.cursor() as cursor:
        if query_id == 1:
            columns = ['crime_id', 'num_reports']
            # cursor.execute(QUERIES[1], ['18:00:00', '22:00:00'])
            cursor.execute(QUERIES[1], [params[0], params[1]])
            results = cursor.fetchall()
        elif query_id == 2:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[2], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 3:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[3], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 4:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[4], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 5:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[5], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 6:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[6], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 7:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[7], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 8:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[8], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 9:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[9], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 10:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[10], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 11:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[11], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 12:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[12], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 13:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[13], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 14:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[14], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        elif query_id == 15:
            columns = ['crime_id', 'num_reports']
            cursor.execute(QUERIES[15], ['18:00:00', '22:00:00'])
            results = cursor.fetchall()
        else:
            results = ['else']
        
        print(cursor.query)


    return results, columns


QUERIES = {
	1: """
	SELECT
		crime_id, COUNT(*) AS num_reports
	FROM 
		report AS r 
		JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
	WHERE
		r_c.category_code = 1 AND (time_occ BETWEEN %s AND %s)
	GROUP BY crime_id
	ORDER BY num_reports DESC;
	""",

	2: """
	SELECT
		r.date_occ, COUNT(*) AS num_reports
	FROM 
		report AS r 
		JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
	WHERE 
		r_c.category_code = 1 AND crime_id = 813 AND (time_occ BETWEEN '10:00:00' AND '22:00:00')
	GROUP BY r.date_occ
	ORDER BY r.date_occ;
	""",

	3: """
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
	""",

	4: """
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
	""",

	5: """
	SELECT 
		r_c.crime_id, COUNT(*) AS num_crimes
	FROM
		report_crime AS r_c 
		JOIN report AS r ON r_c.report_dr_no = r.dr_no
	WHERE
		r_c.category_code = 1
		AND (r.longitude > -118.5 AND  r.longitude < -118.2)
		AND (r.latitude > 34.0 AND  r.longitude < 34.5)
	GROUP BY
		r_c.crime_id
	ORDER BY r_c.crime_id;
	""",

	6: """
	SELECT 
		a.name,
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
	""",

	7: """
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
	""",

	8: """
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
		r_c1.crime_id, r_c2.crime_id
	FROM
		report_crime AS r_c1, report_crime AS r_c2
		JOIN report_area AS r_a ON r_c2.report_dr_no = r_a.report_dr_no
	WHERE
		r_c1.report_dr_no = r_c2.report_dr_no AND
		r_c1.crime_id < r_c2.crime_id AND
		r_a.area_id = (SELECT r_a.area_id FROM most_reported_area)
	ORDER BY r_c1.crime_id, r_c2.crime_id;
	""",

	9: """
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
	""",

	10: """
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
		CONCAT(outer_query.age_group * 5, ' <= x < ', outer_query.age_group * 5) AS age_group,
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
	""",

	11: """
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
			JOIN
				report_area as r_a ON r.dr_no = r_a.report_dr_no
		)
	)
	GROUP BY area_id
	HAVING COUNT(*)>1
	ORDER BY diff_without_crime desc
	LIMIT 1;
	""",

	12: """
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
			JOIN
				report_district as r_d ON r.dr_no = r_d.report_dr_no
		)
	)
	GROUP BY district_id
	HAVING COUNT(*)>1
	ORDER BY diff_without_CRIME desc
	LIMIT 1;
	"""
}