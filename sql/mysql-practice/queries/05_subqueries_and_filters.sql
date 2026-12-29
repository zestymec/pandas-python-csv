USE college;

SELECT * FROM student;

ALTER TABLE student
ADD COLUMN marks INT;

INSERT INTO student (id, name, marks) VALUES
(104, "david", 84),
(105, "emma", 67),
(106, "farhan", 91),
(107, "zara", 53);

-- SQL_SAFE_UPDATES=0 is required to update all rows without a key in WHERE.
SET SQL_SAFE_UPDATES = 0;

UPDATE student
SET marks = FLOOR(40 + RAND() * 61);

SET SQL_SAFE_UPDATES = 1;

SELECT name, marks
FROM student
WHERE marks > (SELECT AVG(marks) FROM student);

SELECT name, marks
FROM student
WHERE marks > 40;

SELECT name, marks
FROM student
WHERE marks % 2 = 0;

-- Depends on goodstudent from schema/01_college_student_payment.sql.
SELECT MAX(marks) AS max_delhi_marks
FROM (
  SELECT marks
  FROM goodstudent
  WHERE city = "Delhi"
) AS delhi_students;
