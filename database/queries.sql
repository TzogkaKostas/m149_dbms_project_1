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




-- DROP SCHEMA public CASCADE;
-- CREATE SCHEMA public;
