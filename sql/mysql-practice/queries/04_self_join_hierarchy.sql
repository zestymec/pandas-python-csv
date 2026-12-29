USE college;

SELECT a.name AS manager_name, b.name AS employee_name
FROM employee AS a
JOIN employee AS b
  ON a.id = b.manager_id;
