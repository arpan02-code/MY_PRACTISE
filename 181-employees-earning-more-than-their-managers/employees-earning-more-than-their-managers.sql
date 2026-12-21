# Write your MySQL query statement below
select e.name AS Employee
FROM employee AS e
JOIN employee AS m
ON e.managerID = m.id
WHERE e.salary > m.salary;