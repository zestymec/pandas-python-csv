https://www.youtube.com/watch?v=hlGoQC332VM
learning fromm here


structured query languages  \\ sequel structerd englush querey languages 

use to interact with relational dbs

create 
read
update 
delet


https://www.youtube.com/watch?v=LEx96-CkB1Q



learnend constaraints datatypes ands sql commands 

select in detail

where clause and simple clauses like not limit extra ..

aggregate functions

1; 29 ;29

order of clauses

foriegin keys 


sql joins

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
drop column grade;

alter table stud
RENAME to student;

truncate table student;


DELETE FROM student
WHERE marks < 80;










228


inner join ....


aliases


249