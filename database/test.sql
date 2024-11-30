WITH crime_1 AS (
    SELECT
        ra.area_id,
        r.date_occ
    FROM
        report r
    JOIN
        report_crime rc ON r.dr_no = rc.report_dr_no
    JOIN
        report_area ra ON r.dr_no = ra.report_dr_no
    WHERE
        rc.crime_id = 510
    GROUP BY
        ra.area_id, r.date_occ
    HAVING
        COUNT(*) > 1
),
crime_2 AS (
    SELECT
        ra.area_id,
        r.date_occ
    FROM
        report r
    JOIN
        report_crime rc ON r.dr_no = rc.report_dr_no
    JOIN
        report_area ra ON r.dr_no = ra.report_dr_no
    WHERE
        rc.crime_id = 330
    GROUP BY
        ra.area_id, r.date_occ
    HAVING
        COUNT(*) > 1
)
SELECT
    a.name AS area_name,
    c1.area_id,
    c1.date_occ
FROM
    crime_1 c1
JOIN
    crime_2 c2 ON c1.area_id = c2.area_id AND c1.date_occ = c2.date_occ
JOIN
    area a ON c1.area_id = a.id
ORDER BY
    c1.area_id, c1.date_occ;
