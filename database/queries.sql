-- query 1
select
	crime_id, count(*) as num_reports
from 
	report as r 
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
	
where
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
select 
    outer_query.area_id,
    outer_query.crime_id,
    outer_query.num_crimes
from (
    select 
        r_a.area_id,
        r_c.crime_id,
        COUNT(*) as num_crimes
    from 
        report as r
        join report_area as r_a on r.dr_no = r_a.report_dr_no
        join report_crime as r_c on r.dr_no = r_c.report_dr_no
	where
		r.date_occ = '2020-01-01 00:00:00'
    group by 
        r_a.area_id, r_c.crime_id
) as outer_query
join (
    select 
        area_id,
        MAX(num_crimes) as max_crimes
    from (
        select 
            r_a.area_id,
            r_c.crime_id,
            COUNT(*) as num_crimes
        from 
            report as r
            join report_area as r_a on r.dr_no = r_a.report_dr_no
            join report_crime as r_c on r.dr_no = r_c.report_dr_no
		where
			r.date_occ = '2020-01-01 00:00:00'
        group by 
            r_a.area_id, r_c.crime_id
    )
    group by area_id
) as inner_query
on outer_query.area_id = inner_query.area_id 
   and outer_query.num_crimes = inner_query.max_crimes
order by outer_query.area_id desc


-- query 4
select 
	DATE_TRUNC('hour', r.time_occ) as hours,
	count(*) as reports_per_hour
from 
	report as r
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
where 
	r.date_occ between '2020-01-01' and '2024-01-01'
group by 
	DATE_TRUNC('hour', r.time_occ)
order by hours


-- query 5
-- Square is defined with 2 points
-- bottom-left point: x1, y1
-- top-right point: x2, y2
-- Example points (3, 1) and (6, 4) 
select 
	r_c.crime_id, count(*) as num_crimes
from
	report_crime as r_c 
	join report as r on r_c.report_dr_no = r.dr_no
where
	r_c.category_code = 1
	and (r.longitude > -118.5 and  r.longitude < -118.2)
	and (r.latitude > 34.0 and  r.longitude < 34.5)
group by
	r_c.crime_id
order by r_c.crime_id

-- query 6
-- for areas
select 
	a.name,
	DATE_TRUNC('day', r.date_rptd) as days,
	count(r_c.crime_id) as num_crimes
from
	report as r
	join report_area as r_a on r.dr_no = r_a.report_dr_no
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
	join area as a on a.id = r_a.area_id
where 
	r.date_rptd between '2020-01-01' and '2024-01-01'
group by 
	a.name, DATE_TRUNC('day', r.date_rptd)
order by num_crimes desc
LIMIT 5

-- for districts
select 
	r_d.district_id,
	DATE_TRUNC('day', r.date_rptd) as days,
	count(r_c.crime_id) as num_crimes
from
	report as r
	join report_district as r_d on r.dr_no = r_d.report_dr_no
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
where 
	r.date_rptd between '2020-01-01' and '2024-01-01'
group by 
	r_d.district_id, DATE_TRUNC('day', r.date_rptd)
order by num_crimes desc
LIMIT 5


-- query 7 
with most_reported_area as (
	select
		r_a.area_id
	from
		report as r
		join report_area as r_a on r.dr_no = r_a.report_dr_no
	where
		r.date_rptd between '2020-01-01' and '2024-01-01'
	group by
		r_a.area_id
	order by count(*) desc
	LIMIT 1
)


select
	distinct on (r_c1.crime_id, r_c2.crime_id)
	r_c1.crime_id, r_c2.crime_id
from
	report_crime as r_c1, report_crime as r_c2
	join report_area as r_a on r_c2.report_dr_no = r_a.report_dr_no
where
	r_c1.report_dr_no = r_c2.report_dr_no and
	r_c1.crime_id < r_c2.crime_id and
	r_a.area_id = (select r_a.area_id from most_reported_area)
order by r_c1.crime_id, r_c2.crime_id


-- query 8
select 
	crime1
from
(
	select
		distinct on (r_c1.crime_id, r_c2.crime_id)
		r_c1.crime_id as crime1, r_c2.crime_id as crime2,
		count(*) as num_crimes
	from
		report_crime as r_c1, report_crime as r_c2
	where
		r_c1.report_dr_no = r_c2.report_dr_no and
		r_c1.crime_id < r_c2.crime_id
		and r_c2.crime_id = 998
	group by r_c1.crime_id, r_c2.crime_id
)
order by num_crimes desc
OFFSET 1
LIMIT 1


-- query 9
with weapons_per_age_group as (
	select 
		width_bucket(r.victim_age, 0, 100, 20) as age_group,
		r_w.weapon_id,
		count(*) as num_weapons
	from
		report as r
		join report_weapon r_w on r.dr_no = r_w.report_dr_no
	where
		victim_age>=0
	group by
		width_bucket(r.victim_age, 0, 100, 20), r_w.weapon_id
	order by
		width_bucket(r.victim_age, 0, 100, 20), num_weapons desc
)



select 
	concat(outer_query.age_group * 5, ' <= x < ', outer_query.age_group * 5) as age_group,
    outer_query.weapon_id,
    outer_query.num_weapons
from ( 
	select * from weapons_per_age_group
) as outer_query
join (
    select 
		age_group,
		max(num_weapons) as max_num_weapons
    from (
        select * from weapons_per_age_group
	)
    group by age_group
) as inner_query
on outer_query.age_group = inner_query.age_group 
   and outer_query.num_weapons = inner_query.max_num_weapons
order by outer_query.age_group


-- query 10
SELECT 
	area_id, max(no_crime) as diff_without_crime
FROM (
	SELECT
		area_id,
		LEAD(date_time) OVER (PARTITION BY area_id ORDER BY date_time) - date_time AS no_crime
	FROM (
	    SELECT
	        ra.area_id,
	        (r.date_occ + r.time_occ) AS date_time
	    FROM
	        report r
	    JOIN
	        report_area ra ON r.dr_no = ra.report_dr_no
		)
)
GROUP BY area_id

-- DROP SCHEMA public CASCADE;
-- CREATE SCHEMA public;
