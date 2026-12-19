CREATE DATABASE college;
CREATE DATABASE IF NOT EXISTS college;
USE COLLEGE;

DROP DATABASE IF EXISTS COMPANY;

CREATE TABLE student(
id INT PRIMARY KEY,
NAME VARCHAR(50),
AGE INT NOT NULL
);

INSERT INTO student VALUES(1 , "UMER" , 26);
INSERT INTO student VALUES(2 , "AZIZ" , 56);

SELECT * FROM student;


SHOW DATABASES;


CREATE database college;]
use college;

create TABLE student(
rollnumber INT PRIMARY KEY ,
name VARCHAR(50)
)

select * from student;

insert INTO student (rollnumber , name) VALUES (23 , "aziz"),(44 , "sad")

drop database college;

practice question 1 
create database bazaurapk;

use bazaurapk;

create table employes(
id int PRIMARY KEY ,
name VARCHAR(50),
sallery int 
)

INSERT INTO employes (id , name , sallery) VALUES (1 , "umer", 40000), (2 , "qasim" , 80000), (3 , "azhar" , 100000)

select * from employes;

DROP database if EXISTS bazaurapk;

CREATE DATABASE college;
USE college;

CREATE TABLE student (
  rollno INT PRIMARY KEY,
  name VARCHAR(50),
  marks INT NOT NULL,
  grade VARCHAR(1),
  city VARCHAR(20)
);

INSERT INTO student
(rollno, name, marks, grade, city)
VALUES
(101, "anil", 78, "C", "Pune"),
(102, "bhumika", 93, "A", "Mumbai"),
(103, "chetan", 85, "B", "Mumbai"),
(104, "dhruv", 96, "A", "Delhi"),
(105, "emanuel", 12, "F", "Delhi"),
(106, "farah", 82, "B", "Delhi");

SELECT * FROM student;



CREATE DATABASE college;
USE college;

CREATE TABLE student (
  rollno INT PRIMARY KEY,
  name VARCHAR(50),
  marks INT NOT NULL,
  grade VARCHAR(1),
  city VARCHAR(20)
);

INSERT INTO student
(rollno, name, marks, grade, city)
VALUES
(101, "anil", 78, "C", "Pune"),
(102, "bhumika", 93, "A", "Mumbai"),
(103, "chetan", 85, "B", "Mumbai"),
(104, "dhruv", 96, "A", "Delhi"),
(105, "emanuel", 12, "F", "Delhi"),
(106, "farah", 82, "B", "Delhi");

SELECT * FROM student;

select rollno , name from student s 

select * from student ORDER by marks DESC LIMIT 3;


select MAX(marks) from student s 


select city , count(rollno) from student group by city;

select city , avg(marks) from student group by city ORDER by avg(marks) ASC;




question 3 practice

create database college;

USE college;

CREATE TABLE IF NOT EXISTS payment (
  customer_id INT PRIMARY KEY,
  customer VARCHAR(50),
  mode VARCHAR(30),
  city VARCHAR(30)
);

INSERT INTO payment (customer_id, customer, mode, city) VALUES
(101, "Olivia Barrett", "Netbanking", "Portland"),
(102, "Ethan Sinclair", "Credit Card", "Miami"),
(103, "Maya Hernandez", "Credit Card", "Seattle"),
(104, "Liam Donovan", "Netbanking", "Denver"),
(105, "Sophia Nguyen", "Credit Card", "New Orleans"),
(106, "Caleb Foster", "Debit Card", "Minneapolis"),
(107, "Ava Patel", "Debit Card", "Phoenix"),
(108, "Lucas Carter", "Netbanking", "Boston"),
(109, "Isabella Martinez", "Netbanking", "Nashville"),
(110, "Jackson Brooks", "Credit Card", "Boston");

SELECT mode, COUNT(*) AS total_transactions
FROM payment
GROUP BY mode;

1;43

more

CREATE DATABASE college;
use college;

CREATE TABLE student (
  rollno INT PRIMARY KEY,
  name VARCHAR(50),
  marks INT NOT NULL,
  grade VARCHAR(1),
  city VARCHAR(20)
);

INSERT INTO student
(rollno, name, marks, grade, city)
VALUES
(101, "anil", 78, "C", "Pune"),
(102, "bhumika", 93, "A", "Mumbai"),
(103, "chetan", 85, "B", "Mumbai"),
(104, "dhruv", 96, "A", "Delhi"),
(105, "emanuel", 12, "F", "Delhi"),
(106, "farah", 82, "B", "Delhi");

SELECT * from student;

alter table student
add COLUMN age int not null default 19;

alter table student
modify age varchar(2);

alter table student
change age stu_age int;

alter table student
drop column stu_age;

alter table student
RENAME to stud;



new joind extra 

DROP TABLE IF EXISTS student;
DROP TABLE IF EXISTS course;

CREATE TABLE student (
  id INT PRIMARY KEY,
  name VARCHAR(50)
);

INSERT INTO student (id, name)
VALUES
(101, "adam"),
(102, "bob"),
(103, "casey");

CREATE TABLE course (
  id INT PRIMARY KEY,
  course VARCHAR(50)
);

INSERT INTO course (id, course)
VALUES
(102, "english"),
(105, "math"),
(103, "science"),
(107, "computer science");

SELECT * FROM student;
SELECT * FROM course;

SELECT * from student inner join course ON student.id = course.id;

SELECT * from student left join course ON student.id = course.id;

SELECT * from student right join course ON student.id = course.id;

SELECT * from student right join course ON student.id = course.id 
UNION
SELECT * from student left join course ON student.id = course.id;

SELECT * from 
student left join 
course ON 
student.id = course.id 
where course.id is null;

SELECT * from 
student right join 
course ON 
student.id = course.id 
where student.id is null;

SELECT * from student right join course ON student.id = course.id 
INTERSECT 
SELECT * from student left join course ON student.id = course.id 
WHERE student.id = course.id is null;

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


CREATE TABLE employee (
  id INT PRIMARY KEY,
  name VARCHAR(50),
  manager_id INT
);

INSERT INTO employee (id, name, manager_id)
VALUES
(101, "adam", 103),
(102, "bob", 104),
(103, "casey", NULL),
(104, "donald", 103);

SELECT * FROM employee;

select a.name as manager_name , b.name from employee as a
join employee as b 
on a.id = b.manager_id;


253

DROP TABLE IF EXISTS student;
DROP TABLE IF EXISTS course;

CREATE TABLE student (
  id INT PRIMARY KEY,
  name VARCHAR(50)
);

INSERT INTO student (id, name)
VALUES
(101, "adam"),
(102, "bob"),
(103, "casey");

CREATE TABLE course (
  id INT PRIMARY KEY,
  course VARCHAR(50)
);

INSERT INTO course (id, course)
VALUES
(102, "english"),
(105, "math"),
(103, "science"),
(107, "computer science");

SELECT * FROM student;
SELECT * FROM course;

SELECT * from student inner join course ON student.id = course.id;

SELECT * from student left join course ON student.id = course.id;

SELECT * from student right join course ON student.id = course.id;

SELECT * from student right join course ON student.id = course.id 
UNION
SELECT * from student left join course ON student.id = course.id;

SELECT * from 
student left join 
course ON 
student.id = course.id 
where course.id is null;

SELECT * from 
student right join 
course ON 
student.id = course.id 
where student.id is null;

SELECT * from student right join course ON student.id = course.id 
INTERSECT 
SELECT * from student left join course ON student.id = course.id 
WHERE student.id = course.id is null;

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


CREATE TABLE employee (
  id INT PRIMARY KEY,
  name VARCHAR(50),
  manager_id INT
);

INSERT INTO employee (id, name, manager_id)
VALUES
(101, "adam", 103),
(102, "bob", 104),
(103, "casey", NULL),
(104, "donald", 103);

SELECT * FROM employee;

select a.name as manager_name , b.name from employee as a
join employee as b 
on a.id = b.manager_id;




SELECT * from student;

ALTER TABLE student
ADD COLUMN marks INT;

INSERT INTO student (id, name, marks)
VALUES
(104, "david", 84),
(105, "emma", 67),
(106, "farhan", 91),
(107, "zara", 53);

UPDATE student
SET marks = FLOOR(40 + RAND() * 61);

SELECT name, marks
FROM student
WHERE marks > (SELECT AVG(marks) FROM student);  dynamic sql query 


SELECT name, marks
FROM student
WHERE marks > 40;

SELECT name, marks
FROM student
WHERE marks % 2 = 0;





CREATE TABLE goodstudent (
  rollno INT PRIMARY KEY,
  name VARCHAR(50),
  marks INT NOT NULL,
  city VARCHAR(20)
);

INSERT INTO goodstudent (rollno, name, marks, city)
VALUES
(101, "anil", 78, "Pune"),
(102, "bhumika", 93, "Mumbai"),
(103, "chetan", 85, "Mumbai"),
(104, "dhruv", 96, "Delhi"),
(105, "emanuel", 92, "Delhi"),
(106, "farah", 82, "Delhi");

SELECT MAX(marks) AS max_delhi_marks
FROM (
  SELECT marks
  FROM goodstudent
  WHERE city = "Delhi"
) AS delhi_students;



 learnend view and. extra 








