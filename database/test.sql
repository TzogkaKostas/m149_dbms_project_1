select 
	area_id
from
	report as r
	join report_area as r_a on r.dr_no = r_a.report_dr_no
	join report_crime as r_c on r.dr_no = r_c.report_dr_no
group by 
	area_id
having
	count(crime_id = 510)>1 and count(crime_id = 330)>1;	
