# Database design

## Normalization
The normalization could be partitioned in the following 5 parts/steps:

Step 1:
- A table named `report` was created to store the basic information for each report. The fields are `DR_NO`, `Date Rptd`, `DATE OCC`, `TIME OCC`, `Vict Age`, `Vict Sex`, `Vict Descent`, `LOCATION`, `Cross Street`, `LAT` and `LON`. `DR_NO` was selected as primary key.

Step 2:
- `AREA NAME`, `Premis Desc`, `Weapon Desc` and `Status Desc` fields are the same for each `AREA`, `Premis Cd`, `Weapon Used Cd` and `Status`, accordingly. To decrease data redundancy, 4 seperate tables, `area`, `premise`, `weapon` and `status`, were created for these fields. `AREA`, `Premis Cd`, `Weapon Used Cd` and `Status` fields were selected as primary keys.

Step 3:
- The seperation of Step 2 makes the need of creating the tables `report_area`, `report_premise`, `report_weapon` and `report_status` in order to relate table `report` with each of these tables. Each table has 2 fields. The first one, which is the primary key, is `DR_NO`. The second field is the primary key of the tables `area`, `premise`, `weapon` and `status`, accordingly. These tables make queries on areas, premises, weapons and status more efficient.
- Also, a table named `report_district` was created. It contains fields `DR_NO`, which is the primary key, and `Rpt Dist No`. This table could be avoided and `Rpt Dist No` could be added as field in in table `report`. However, there are queries which need to search for reports per district. So having a seperate table for this could make those queries more efficient.

Step 4:
- For crimes, a table named `crime` was created. It contains `Crm Cd`, which is the primary key, and `Crm Cd Desc` as fields. 
- Also, a table named `report_crime` was created. It contains fields `DR_NO`, which is the primary key, `Crm Cd` and `category_code`. `category_code` was needed to distinguish between fields `Crm Cd 1`, `Crm Cd 2`, `Crm Cd 3` and `Crm Cd 4`. Below a simple example shows how `crime` and `report_crime` tables will look after the insertion of 2 example entries.
  
#### `crime`
| DR_NO     | Crm Cd 1 | Crm Cd Desc          | Crm Cd 2 | Crm Cd 3 | Crm Cd 4 |
|-----------|----------|----------------------|----------|----------|----------|
| 190326475 | 510      | VEHICLE - STOLEN     | 480      | 343      |          |
| 200106753 | 330      | BURGLARY FROM VEHICLE| 998      | 812      |          |

---

#### `crime`

| crime_id   | crime_description        |
|------------|--------------------------|
| 510        | VEHICLE - STOLEN         |
| 480        | NULL                     |
| 343        | NULL                     |
| 330        | BURGLARY FROM VEHICLE    |
| 998        | NULL                     |
| 812        | NULL                     |

---

#### `report_crime`

| report_dr_no | crime_id | category_code |
|--------------|----------|---------------|
| 190326475    | 510      | 1             |
| 190326475    | 480      | 2             |
| 190326475    | 343      | 3             |
| 200106753    | 330      | 1             |
| 200106753    | 998      | 2             |
| 200106753    | 812      | 3             |


Step 5:
- For mocodes, a table named `report_mocode` was created. It contains `DR_NO` and `mocode_id` as fields. Both fields are part of the primary because each report can have multiple mocodes.

## Indices
Based on the project requirements, indices are mostly needed on primary keys. There was no need to create indices on primary keys because PostgreSQL automatically creates them.

Also, indices were created on columns `date_occ`, `date_rptd`, `time_occ`. 
`date_occ`, `date_rptd` and `time_occ` are very frequently used in _range_ queries which means that a b+tree can greatly improve the performance.


## Data cleaning
The following actions were needed in order to handle some inconsistent values in the dataset:

- victic_age: smallint was chosen as type because there was an entry with 3 characters (120)
- df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC': This was needed because there are entries with field 'Status DESC' equal to 'UNK' but 'Status' empty.
- There are cases where 'Crm Cd' is not equal to 'Crm Cd 1'. This is ignored.