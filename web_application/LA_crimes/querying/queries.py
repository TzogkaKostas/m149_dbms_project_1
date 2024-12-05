from django.db import connection

g_insertion = False

def check_if_exists(cursor, table, id_name, id):
	query = f"SELECT COUNT(*) FROM {table} WHERE {id_name} = %s"
	cursor.execute(query, [id])
	return cursor.fetchone()[0]

def insert_data_part_1(cursor, data):
	global g_insertion

	if check_if_exists(cursor, 'report', 'dr_no', data[0]):
		return False
	
	cursor.execute("SET datestyle = 'MDY';")

	insert_query = "INSERT INTO report " + \
						" VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

	cursor.execute(insert_query, data)

	g_insertion = True

	return True

def insert_data_part_2(cursor, table, data):
	global g_insertion

	if check_if_exists(cursor, table, 'id', data[0]):
		return
	
	insert_query = "INSERT INTO " + table + " VALUES (%s, %s)"
	cursor.execute(insert_query, data)

	g_insertion = True

def insert_data_part_3(cursor, table, data):
	global g_insertion

	if check_if_exists(cursor, table, 'report_dr_no', data[0]):
		return
	
	insert_query = "INSERT INTO " + table + " VALUES (%s, %s)"
	cursor.execute(insert_query, data)

	g_insertion = True

def insert_data_part_4(cursor, data):
	global g_insertion

	if check_if_exists(cursor, 'report_crime', 'report_dr_no', data[0]):
		return
	
	insert_query = "INSERT INTO report_crime" + " VALUES (%s, %s, %s)"
	cursor.execute(insert_query, data)

	g_insertion = True

def insert_data_part_5(cursor, dr_no, data):
	global g_insertion

	if check_if_exists(cursor, 'report_mocode', 'report_dr_no', dr_no):
		return
	
	data = [(dr_no, mocode) for mocode in data.split()]

	insert_query = "INSERT INTO report_mocode " + " VALUES (%s, %s)"

	cursor.executemany(insert_query, data)

	g_insertion = True

def insert_data(report_data):
	global g_insertion

	dr_no = report_data['DR_NO']
	date_rptd = report_data.get('Date_Rptd')
	date_occ = report_data.get('DATE_OCC')
	time_occ = report_data.get('TIME_OCC')
	area = report_data.get('AREA')
	area_name = report_data.get('AREA_NAME')
	rpt_dist_no = report_data.get('Rpt_Dist_No')
	crm_cd = report_data.get('Crm_Cd')
	crm_cd_desc = report_data.get('Crm_Cd_Desc')
	mocodes = report_data.get('Mocodes')
	vict_age = report_data.get('Vict_Age')
	vict_sex = report_data.get('Vict_Sex')
	vict_descent = report_data.get('Vict_Descent')
	premis_cd = report_data.get('Premis_Cd')
	premis_desc = report_data.get('Premis_Desc')
	weapon_used_cd = report_data.get('Weapon_Used_Cd')
	weapon_desc = report_data.get('Weapon_Desc')
	status = report_data.get('Status')
	status_desc = report_data.get('Status_Desc')
	crm_cd_1 = report_data.get('Crm_Cd_1')
	crm_cd_2 = report_data.get('Crm_Cd_2')
	crm_cd_3 = report_data.get('Crm_Cd_3')
	crm_cd_4 = report_data.get('Crm_Cd_4')
	location = report_data.get('LOCATION')
	cross_street = report_data.get('Cross_Street')
	lat = report_data.get('LAT')
	lon = report_data.get('LON')

	report_data = [
		dr_no, date_rptd, date_occ, time_occ,
		vict_age, vict_sex, vict_descent,
		location, cross_street, lat, lon
	]

	cursor = connection.cursor()

	# g_insertion = False

	print(g_insertion)

	insertion_status = insert_data_part_1(cursor, report_data)
	if not insertion_status: 
		print("already inserted")
		return False
	
	print(g_insertion)

	if area:
		insert_data_part_2(cursor, 'area', [area, area_name])
		insert_data_part_3(cursor, 'report_area', [dr_no, area])
	if premis_cd:
		insert_data_part_2(cursor, 'premise', [premis_cd, premis_desc])
		insert_data_part_3(cursor, 'report_premise', [dr_no, premis_cd])
	if weapon_used_cd:
		insert_data_part_2(cursor, 'weapon', [weapon_used_cd, weapon_desc])
		insert_data_part_3(cursor, 'report_weapon', [dr_no, weapon_used_cd])
	if status:
		insert_data_part_2(cursor, 'status', [status, status_desc])
		insert_data_part_3(cursor, 'report_status', [dr_no, status])
	if rpt_dist_no:
		insert_data_part_3(cursor, 'report_district', [dr_no, rpt_dist_no])

	if crm_cd:
		insert_data_part_2(cursor, 'crime', [crm_cd, crm_cd_desc])
		insert_data_part_4(cursor, [dr_no, crm_cd, 1])
	if crm_cd_2:
		insert_data_part_2(cursor, 'crime', [crm_cd_2, ''])
		insert_data_part_4(cursor, [dr_no, crm_cd_2, 2])
	if crm_cd_3:
		insert_data_part_2(cursor, 'crime', [crm_cd_3, ''])
		insert_data_part_4(cursor, [dr_no, crm_cd_3, 3])
	if crm_cd_4:
		insert_data_part_2(cursor, 'crime', [crm_cd_4, ''])
		insert_data_part_4(cursor, [dr_no, crm_cd_4, 4])

	if mocodes:
		insert_data_part_5(cursor, dr_no, mocodes)

	connection.commit()

	cursor.close()
	connection.close()

	return g_insertion


def execute_query(query_id, params):
	print("query_id selected: ", query_id)
	columns = []
	query = "..."
	results = ['None']
	sql_params = []

	with connection.cursor() as cursor:
		if query_id == 1:
			columns = ['crime_id', 'num_reports']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['18:00:00', '22:00:00']
			cursor.execute(QUERIES[1], sql_params)
			results = cursor.fetchall()

		elif query_id == 2:
			columns = ['date_occ', 'num_reports']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1], params[2]]
			else:
				sql_params = [813, '18:00:00', '22:00:00']
			cursor.execute(QUERIES[2], sql_params)
			results = cursor.fetchall()

		elif query_id == 3:
			columns = ['area_id', 'crime_id', 'num_crimes']
			# the same parameter is needed twice
			if any(p != "" for p in params):
				sql_params = [params[0], params[0]]
			else:
				sql_params = ['2020-01-01', '2020-01-01']
			cursor.execute(QUERIES[3], sql_params)
			sql_params = sql_params[0]
			results = cursor.fetchall()

		elif query_id == 4:
			columns = ['hours', 'reports_per_hour']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['2020-01-01', '2024-01-01']
			cursor.execute(QUERIES[4], sql_params)
			results = cursor.fetchall()

		elif query_id == 5:
			columns = ['crime_id', 'num_crimes']
			if any(p != "" for p in params):
				sql_params = [params[0], params[2], params[1], params[3]]
			else:
				sql_params = [34.0, 34.1, -118.4, -118.2]

			cursor.execute(QUERIES[5], sql_params)
			sql_params = [sql_params[0], sql_params[2], sql_params[1],sql_params[3]]
			print(cursor.query)
			results = cursor.fetchall()

		elif query_id == 6:
			columns = ['area_name', 'days', 'num_crimes']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['2020-01-01', '2024-01-01']
			cursor.execute(QUERIES[6], sql_params)
			results = cursor.fetchall()

		elif query_id == 7: # query 6b
			columns = ['district_id', 'days', 'num_crimes']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['2020-01-01', '2024-01-01']
			cursor.execute(QUERIES[7], sql_params)
			results = cursor.fetchall()

		elif query_id == 8: # query 7
			columns = ['crime1', 'crime2']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['2020-01-01', '2024-01-01']
			cursor.execute(QUERIES[8], sql_params)
			results = cursor.fetchall()

		elif query_id == 9: # query 8
			columns = ['crime1']
			if any(p != "" for p in params):
				sql_params = [params[0]]
			else:
				sql_params = [998]
			cursor.execute(QUERIES[9], sql_params)
			results = cursor.fetchall()

		elif query_id == 10: # query 9
			columns = ['age_group', 'weapon_id', 'num_weapons']
			cursor.execute(QUERIES[10])
			results = cursor.fetchall()

		elif query_id == 11: # query 10a
			columns = ['area_id', 'diff_without_time']
			if any(p != "" for p in params):
				sql_params = [params[0]]
			else:
				sql_params = [510]
			cursor.execute(QUERIES[11], sql_params)
			results = cursor.fetchall()

		elif query_id == 12: # query 10b
			columns = ['district_id', 'diff_without_time']
			if any(p != "" for p in params):
				sql_params = [params[0]]
			else:
				sql_params = [510]
			cursor.execute(QUERIES[12], sql_params)
			results = cursor.fetchall()

		elif query_id == 13: # query 11
			columns = ['area_name', 'date_occ']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['CHILD ANNOYING (17YRS & UNDER)', 'THEFT OF IDENTITY']
			cursor.execute(QUERIES[13], sql_params)
			results = cursor.fetchall()

		elif query_id == 14: # query 12
			columns = ['crime_id', 'weapon_id', 'date_occ', 'num_reports_per_diff_area']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1]]
			else:
				sql_params = ['18:00:00', '22:00:00']
			cursor.execute(QUERIES[14], sql_params)
			results = cursor.fetchall()

		elif query_id == 15: # query 13
			columns = ['date_occ', 'area_name', 'weapon_description', 'crime_description', 'list_of_dr_no']
			if any(p != "" for p in params):
				sql_params = [params[0], params[1], params[2]]
			else:
				sql_params = ['10:00:00', '22:00:00', 10]
			cursor.execute(QUERIES[15], sql_params)
			results = cursor.fetchall()

		elif query_id == 16: # query by area
			columns = ["dr_no", "date_rptd", "date_occ", "time_occ",
					   	"victim_age", "victim_sex", "victim_descent",
					   	"location", "cross_street", "latitude", "longitude",
						"area_name"]
			if any(p != "" for p in params):
				sql_params = [params[0]]
			else:
				sql_params = ['Central']
			cursor.execute(QUERIES[16], sql_params)
			results = cursor.fetchall()

		query = cursor.query.decode('utf-8').replace('\n', '<br>').replace('\t', '&nbsp;' * 4)

	return results, columns, query, sql_params


QUERIES = {
	1: """
	-- query 1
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
	-- query 2
	SELECT
		r.date_occ, COUNT(*) AS num_reports
	FROM 
		report AS r 
		JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
	WHERE 
		r_c.category_code = 1 AND crime_id = %s AND (time_occ BETWEEN %s AND %s)
	GROUP BY r.date_occ
	ORDER BY r.date_occ;
	""",

	3: """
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
			r.date_occ = %s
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
				r.date_occ = %s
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
	-- query 4
	SELECT 
		DATE_TRUNC('hour', r.time_occ) AS hours,
		COUNT(*) AS reports_per_hour
	FROM 
		report AS r
		JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
	WHERE 
		r.date_occ BETWEEN %s AND %s
	GROUP BY 
		DATE_TRUNC('hour', r.time_occ)
	ORDER BY hours;
	""",

	5: """
	-- query 5
	-- Box Square is defined with 2 points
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
		AND (r.latitude > %s AND  r.latitude < %s)
		AND (r.longitude > %s AND  r.longitude < %s)
	GROUP BY
		r_c.crime_id
	ORDER BY r_c.crime_id;
	""",

	6: """
	-- query 6a
	-- for areas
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
		r.date_rptd BETWEEN %s AND %s
	GROUP BY 
		a.name, DATE_TRUNC('day', r.date_rptd)
	ORDER BY num_crimes DESC
	LIMIT 5;
	""",

	7: """
	-- query 6b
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
		r.date_rptd BETWEEN %s AND %s
	GROUP BY 
		r_d.district_id, DATE_TRUNC('day', r.date_rptd)
	ORDER BY num_crimes DESC
	LIMIT 5;
	""",

	8: """
	-- query 7
	WITH most_reported_area AS (
		SELECT
			r_a.area_id
		FROM
			report AS r
			JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
		WHERE
			r.date_rptd BETWEEN %s AND %s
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
		r_a.area_id = (SELECT area_id FROM most_reported_area)
	ORDER BY r_c1.crime_id, r_c2.crime_id;
	""",

	9: """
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
			AND r_c2.crime_id = %s
		GROUP BY r_c1.crime_id, r_c2.crime_id
	)
	ORDER BY num_crimes DESC
	OFFSET 1
	LIMIT 1;
	""",

	10: """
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
	""",

	11: """
	-- query 10a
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
				r_c.crime_id = %s
		)
	)
	GROUP BY area_id
	HAVING COUNT(*)>1
	ORDER BY diff_without_crime desc
	LIMIT 1;
	""",

	12: """
	-- query 10b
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
				r_c.crime_id = %s
		)
	)
	GROUP BY district_id
	HAVING COUNT(*)>1
	ORDER BY diff_without_crime desc
	LIMIT 1;
	""",

	13: """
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
		c.description = %s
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
		c.description = %s
	GROUP BY
		a.name, r.date_occ
	HAVING 
		COUNT(*) > 1;
	""",

	14: """
	-- query 12
	SELECT
		r.date_rptd, r_w.weapon_id, COUNT(r.dr_no) AS num_reports
		FROM report r
		JOIN report_weapon r_w ON r.dr_no = r_w.report_dr_no
		JOIN report_area r_a ON r.dr_no = r_a.report_dr_no
	WHERE
		r.time_occ BETWEEN %s AND %s
	GROUP BY
		r.date_rptd, r_w.weapon_id
	HAVING
		COUNT(DISTINCT r_a.area_id) > 1;
	""",

	15: """
	SELECT 
		r.date_occ, a.name as area_name, w.description as weapon_description,
		c.description as crime_description, ARRAY_AGG(r.dr_no) as list_of_dr_no
	FROM 
		report AS r
		JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
		JOIN report_weapon AS r_w ON r.dr_no = r_w.report_dr_no
		JOIN report_crime AS r_c ON r.dr_no = r_c.report_dr_no
		JOIN area as a on a.id = r_a.area_id
		JOIN weapon as w on w.id = r_w.weapon_id
		JOIN crime as c on c.id = r_c.crime_id
	WHERE
		r.time_occ BETWEEN %s AND %s
	GROUP BY
		r.date_occ, a.name, w.description, c.description
	HAVING
		COUNT(r.dr_no) = %s
	ORDER BY
		r.date_occ, a.name, w.description, c.description
	""",

	16: """
	-- query 0
	-- search reports by an area name
	SELECT
		r.*, a.name as area_name
	FROM
		report AS r
		JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
		JOIN area AS a ON r_a.area_id = a.id
	WHERE
		a.name = %s;
	""",

}