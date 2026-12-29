USE college;

SELECT rollno, name
FROM student;

SELECT *
FROM student
ORDER BY marks DESC
LIMIT 3;

SELECT MAX(marks) AS max_marks
FROM student;

SELECT city, COUNT(rollno) AS student_count
FROM student
GROUP BY city;

SELECT city, AVG(marks) AS avg_marks
FROM student
GROUP BY city
ORDER BY AVG(marks) ASC;

SELECT mode, COUNT(*) AS total_transactions
FROM payment
GROUP BY mode;
