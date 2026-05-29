#Create Database
CREATE DATABASE StudentDB;
USE StudentDB;

#Students Table
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    department VARCHAR(50)
);

#Courses Table
CREATE TABLE courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100),
    credits INT
);

#Enrollments Table
CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    course_id INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);
#Sample Students
INSERT INTO students (name, email, department) VALUES
('Bharath', 'bharath@gmail.com', 'CSE'),
('Arun', 'arun@gmail.com', 'IT'),
('Kumar', 'kumar@gmail.com', 'ECE'),
('Priya', 'priya@gmail.com', 'CSE'),
('Divya', 'divya@gmail.com', 'IT');

#Sample Courses
INSERT INTO courses (course_name, credits) VALUES
('Python', 4),
('Database Management', 3),
('Web Development', 4);

#Sample Enrollments
INSERT INTO enrollments (student_id, course_id) VALUES
(1,1),
(1,2),
(2,1),
(3,2),
(4,1),
(4,3);

#SQL TASK 1
#Students enrolled in multiple courses
SELECT
    s.student_id,
    s.name,
    COUNT(e.course_id) AS total_courses
FROM students s
JOIN enrollments e
ON s.student_id = e.student_id
GROUP BY s.student_id, s.name
HAVING COUNT(e.course_id) > 1;

#SQL TASK 2
#Total students in each course
SELECT
    c.course_name,
    COUNT(e.student_id) AS total_students
FROM courses c
LEFT JOIN enrollments e
ON c.course_id = e.course_id
GROUP BY c.course_name;

#SQL TASK 3
#Top enrolled course
SELECT
    c.course_name,
    COUNT(e.student_id) AS total_students
FROM courses c
JOIN enrollments e
ON c.course_id = e.course_id
GROUP BY c.course_name
ORDER BY total_students DESC
LIMIT 1;

#SQL TASK 4
#Students not enrolled in any course
SELECT
    s.student_id,
    s.name
FROM students s
LEFT JOIN enrollments e
ON s.student_id = e.student_id
WHERE e.student_id IS NULL;

#SQL TASK 5
#Department-wise student count
SELECT
    department,
    COUNT(*) AS total_students
FROM students
GROUP BY department;