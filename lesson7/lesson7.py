import sqlite3

db = sqlite3.connect(":memory:")   # temporary database
db.executescript("""
CREATE TABLE dept (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE emp (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary INTEGER,
    dept_id INTEGER REFERENCES dept(id)
);
INSERT INTO dept VALUES (1,'IT'), (2,'HR');
INSERT INTO emp VALUES
    (1,'Asha',50000,1), (2,'Ravi',40000,1),
    (3,'Meena',45000,2), (4,'John',30000,NULL);
""")

def run(query):
    print(db.execute(query).fetchall())

# 1. Select, filter, sort
run("SELECT name, salary FROM emp WHERE salary > 35000 ORDER BY salary DESC")

# 2. Update and delete (always check the WHERE)
run("UPDATE emp SET salary = 42000 WHERE id = 2")
run("DELETE FROM emp WHERE id = 99")

# 3. INNER JOIN: only matching rows
run("SELECT e.name, d.name FROM emp e JOIN dept d ON e.dept_id = d.id")

# 4. LEFT JOIN: every employee, even without a department
run("SELECT e.name, d.name FROM emp e LEFT JOIN dept d ON e.dept_id = d.id")

# 5. Group and filter groups
run("""SELECT dept_id, COUNT(*), AVG(salary) FROM emp
       GROUP BY dept_id HAVING COUNT(*) > 1""")

