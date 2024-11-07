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
select
	area_id, count(*) as num_reports
from 
	report as r 
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
	join report_area as r_a on r.dr_no = r_a.report_dr_no
WHERE
	date_occ = '2020-01-01 00:00:00'
group by r_a.area_id
order by num_reports desc

select * from crime order by id;


select 
	area_id, crime_id, max(num_crimes) AS max_crimes
from
(
	select
		r_a.area_id, r_c.crime_id, count(*) as num_crimes
	from 
		report as r 
		join report_area as r_a on r.dr_no = r_a.report_dr_no
		join report_crime as r_c on r.dr_no = r_c.report_dr_no
	group by r_a.area_id, r_c.crime_id
	order by r_a.area_id, num_crimes desc
) test
group by area_id





-- DROP SCHEMA public CASCADE;
-- CREATE SCHEMA public;
