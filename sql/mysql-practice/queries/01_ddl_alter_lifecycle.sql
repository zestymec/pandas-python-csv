USE college;

ALTER TABLE student
ADD COLUMN age INT NOT NULL DEFAULT 19;

ALTER TABLE student
MODIFY age VARCHAR(2);

ALTER TABLE student
CHANGE age stu_age INT;

ALTER TABLE student
DROP COLUMN stu_age;

ALTER TABLE student
DROP COLUMN grade;

ALTER TABLE student
RENAME TO stud;

ALTER TABLE stud
RENAME TO student;

-- SQL_SAFE_UPDATES=0 is required in strict mode for DELETE without a key in WHERE; TRUNCATE clears all rows.
SET SQL_SAFE_UPDATES = 0;

DELETE FROM student
WHERE marks < 80;

SET SQL_SAFE_UPDATES = 1;

TRUNCATE TABLE student;
