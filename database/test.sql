select 
	*
from
	crime as c1
	join crime as c2 on c1.id = c2.id
where c1.id and c2.id in
(	
	select 
		r_c.crime_id
	from
		report_crime as r_c
		join report_area as r_a on r_c.report_dr_no = r_a.report_dr_no
	where r_a.area_id = (
		select
			r_a.area_id
		from
			report as r
			join report_area as r_a on r.dr_no = r_a.report_dr_no
		group by
			r_a.area_id
		order by count(*) desc
		LIMIT 1
	)
)



SELECT *
FROM report_crime AS r_c
WHERE r_c.area_id = (
    SELECT r_a.area_id
    FROM report AS r
    JOIN report_area AS r_a ON r.dr_no = r_a.report_dr_no
    GROUP BY r_a.area_id
    ORDER BY COUNT(*) DESC
    LIMIT 1
);


with top_area_crimes as (
    select 
        r_c.crime_id
    from
        report_crime as r_c
        join report_area as r_a on r_c.report_dr_no = r_a.report_dr_no
    where r_a.area_id = (
        select
            r_a.area_id
        from
            report as r
            join report_area as r_a on r.dr_no = r_a.report_dr_no
        group by
            r_a.area_id
        order by count(*) desc
        LIMIT 1
    )
)


selected

select 
	c1.id, c2.id
from
    crime as c1, crime as c2
where 
	c1.id < c2.id and
    -- c1.id in (top_area_crimes) and
    -- c2.id in (top_area_crimes)
	
    c1.id in (select crime_id from top_area_crimes) and
    c2.id in (select crime_id from top_area_crimes)
order by c1.id, c2.id;




select
	r_c.report_dr_no, count(r_c.crime_id)
from
	report_crime  as r_c
group by r_c.report_dr_no
order by count desc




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


