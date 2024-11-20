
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


select
	age_group,
	max(num_weapons) as max_num_weapons
from
(
	select 
		concat((width_bucket(r.victim_age, 0, 100, 20) - 1) * 5,
				' <= x < ', 
				(width_bucket(r.victim_age, 0, 100, 20) * 5)) as age_group,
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
) as inner_query
group by
	age_group
order by
	age_group
	



















select
	*
from
	report as r
	join report_weapon r_w on r.dr_no = r_w.report_dr_no
where
	victim_age>=0 and victim_age<5
order by 
	weapon_id


select
	-- r.*,
	r_w.weapon_id,
	count(r_w.weapon_id) as num_weapons
from
	report as r
	join report_weapon r_w on r.dr_no = r_w.report_dr_no
where
	victim_age>=0 and victim_age<5
group by
	r_w.weapon_id
order by r_w.weapon_id


SELECT
	r.victim_age,
	width_bucket(r.victim_age, 0, 100, 20) AS bucket, -- 20 buckets from 0 to 100 (5 years each)
	CONCAT((width_bucket(r.victim_age, 0, 100, 20) - 1) * 5, '-', (width_bucket(r.victim_age, 0, 100, 20) * 5 - 1)) AS age_group,
	rw.weapon_id
FROM
	report AS r
JOIN
	report_weapon AS rw ON r.dr_no = rw.report_dr_no



SELECT 
    width_bucket(victim_age, 0, 100, 20) AS bucket,
    r_w.weapon_id,
    COUNT(r_w.weapon_id) AS num_weapons,
    COUNT(r.victim_age) AS bucket_count
FROM
    report AS r
JOIN
    report_weapon AS r_w ON r.dr_no = r_w.report_dr_no
WHERE
    victim_age >= 0
GROUP BY
    width_bucket(victim_age, 0, 100, 20), r_w.weapon_id
ORDER BY
    width_bucket(victim_age, 0, 100, 20);