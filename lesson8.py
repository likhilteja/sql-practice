import sqlite3

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")   # SQLite needs this
db.executescript("""
CREATE TABLE student (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE
);
CREATE TABLE course (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    teacher TEXT NOT NULL
);
CREATE TABLE enrolment (              -- links the two
    student_id INTEGER REFERENCES student(id),
    course_id INTEGER REFERENCES course(id),
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO student VALUES (1,'asha@example.com');
INSERT INTO course VALUES (1,'Python','Rao'), (2,'SQL','Devi');
INSERT INTO enrolment VALUES (1,1), (1,2);
""")

query = """
SELECT s.email, c.title, c.teacher
FROM enrolment e
JOIN student s ON s.id = e.student_id
JOIN course c ON c.id = e.course_id
"""
print(db.execute(query).fetchall())

