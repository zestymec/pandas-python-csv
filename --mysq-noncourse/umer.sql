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
