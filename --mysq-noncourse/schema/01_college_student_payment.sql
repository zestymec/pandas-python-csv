-- Warning: drops temporary tables/databases while setting up the college schema.
CREATE DATABASE IF NOT EXISTS college;
USE college;

DROP DATABASE IF EXISTS COMPANY;
DROP TABLE IF EXISTS student;

CREATE TABLE student (
  id INT PRIMARY KEY,
  NAME VARCHAR(50),
  AGE INT NOT NULL
);

INSERT INTO student VALUES (1, "UMER", 26);
INSERT INTO student VALUES (2, "AZIZ", 56);

SELECT * FROM student;
SHOW DATABASES;

DROP TABLE IF EXISTS student;

CREATE TABLE student (
  rollnumber INT PRIMARY KEY,
  name VARCHAR(50)
);

INSERT INTO student (rollnumber, name) VALUES
(23, "aziz"),
(44, "sad");

SELECT * FROM student;

DROP TABLE IF EXISTS student;

CREATE DATABASE IF NOT EXISTS bazaurapk;
USE bazaurapk;

DROP TABLE IF EXISTS employes;

CREATE TABLE employes (
  id INT PRIMARY KEY,
  name VARCHAR(50),
  sallery INT
);

INSERT INTO employes (id, name, sallery) VALUES
(1, "umer", 40000),
(2, "qasim", 80000),
(3, "azhar", 100000);

SELECT * FROM employes;

DROP DATABASE IF EXISTS bazaurapk;

USE college;

DROP TABLE IF EXISTS student;

CREATE TABLE student (
  rollno INT PRIMARY KEY,
  name VARCHAR(50),
  marks INT NOT NULL,
  grade VARCHAR(1),
  city VARCHAR(20)
);

INSERT INTO student (rollno, name, marks, grade, city) VALUES
(101, "anil", 78, "C", "Pune"),
(102, "bhumika", 93, "A", "Mumbai"),
(103, "chetan", 85, "B", "Mumbai"),
(104, "dhruv", 96, "A", "Delhi"),
(105, "emanuel", 12, "F", "Delhi"),
(106, "farah", 82, "B", "Delhi");

SELECT * FROM student;

DROP TABLE IF EXISTS payment;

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

DROP TABLE IF EXISTS goodstudent;

CREATE TABLE goodstudent (
  rollno INT PRIMARY KEY,
  name VARCHAR(50),
  marks INT NOT NULL,
  city VARCHAR(20)
);

INSERT INTO goodstudent (rollno, name, marks, city) VALUES
(101, "anil", 78, "Pune"),
(102, "bhumika", 93, "Mumbai"),
(103, "chetan", 85, "Mumbai"),
(104, "dhruv", 96, "Delhi"),
(105, "emanuel", 92, "Delhi"),
(106, "farah", 82, "Delhi");
