-- Warning: drops and recreates student, course, and employee in college.
CREATE DATABASE IF NOT EXISTS college;
USE college;

DROP TABLE IF EXISTS student;
DROP TABLE IF EXISTS course;

CREATE TABLE student (
  id INT PRIMARY KEY,
  name VARCHAR(50)
);

INSERT INTO student (id, name) VALUES
(101, "adam"),
(102, "bob"),
(103, "casey");

CREATE TABLE course (
  id INT PRIMARY KEY,
  course VARCHAR(50)
);

INSERT INTO course (id, course) VALUES
(102, "english"),
(105, "math"),
(103, "science"),
(107, "computer science");

SELECT * FROM student;
SELECT * FROM course;

DROP TABLE IF EXISTS employee;

CREATE TABLE employee (
  id INT PRIMARY KEY,
  name VARCHAR(50),
  manager_id INT
);

INSERT INTO employee (id, name, manager_id) VALUES
(101, "adam", 103),
(102, "bob", 104),
(103, "casey", NULL),
(104, "donald", 103);

SELECT * FROM employee;
