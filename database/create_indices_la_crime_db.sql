BEGIN;

CREATE INDEX idx_date_rptd ON report (date_rptd);
CREATE INDEX idx_date_occ ON report (date_occ);
CREATE INDEX idx_time_occ ON report (time_occ);

END;
