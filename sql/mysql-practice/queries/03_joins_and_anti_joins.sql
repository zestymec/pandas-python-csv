USE college;

SELECT *
FROM student
INNER JOIN course ON student.id = course.id;

SELECT *
FROM student
LEFT JOIN course ON student.id = course.id;

SELECT *
FROM student
RIGHT JOIN course ON student.id = course.id;

-- MySQL has no FULL OUTER JOIN; emulate it by combining RIGHT and LEFT JOIN with UNION.
SELECT *
FROM student
RIGHT JOIN course ON student.id = course.id
UNION
SELECT *
FROM student
LEFT JOIN course ON student.id = course.id;

SELECT *
FROM student
LEFT JOIN course ON student.id = course.id
WHERE course.id IS NULL;

SELECT *
FROM student
RIGHT JOIN course ON student.id = course.id
WHERE student.id IS NULL;

-- Invalid anti-join attempt from raw notes (INTERSECT returns common rows, and `a = b IS NULL` is invalid):
-- SELECT * FROM student RIGHT JOIN course ON student.id = course.id
-- INTERSECT
-- SELECT * FROM student LEFT JOIN course ON student.id = course.id
-- WHERE student.id = course.id IS NULL;

SELECT s.id AS student_id, s.name, c.id AS course_id, c.course
FROM student s
LEFT JOIN course c ON s.id = c.id
WHERE c.id IS NULL
UNION
SELECT s.id AS student_id, s.name, c.id AS course_id, c.course
FROM student s
RIGHT JOIN course c ON s.id = c.id
WHERE s.id IS NULL;

SELECT s.id
FROM student s
LEFT JOIN course c ON s.id = c.id
WHERE c.id IS NULL
UNION
SELECT c.id
FROM student s
RIGHT JOIN course c ON s.id = c.id
WHERE s.id IS NULL;
