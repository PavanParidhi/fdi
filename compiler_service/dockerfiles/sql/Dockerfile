# Use a lightweight base image
FROM alpine:latest

# Install SQLite
RUN apk update && \
    apk add --no-cache sqlite

# Create a directory for the database
RUN mkdir -p /data

# Create and populate the database with the new, richer schema
# Note: AUTO_INCREMENT is not standard in SQLite, INTEGER PRIMARY KEY provides this behavior.
RUN sqlite3 /data/database.db " \
    CREATE TABLE Employees ( \
        id INTEGER PRIMARY KEY, \
        name TEXT, \
        department TEXT, \
        salary INTEGER \
    ); \
    INSERT INTO Employees (id, name, department, salary) VALUES \
    (1, 'Alice', 'Engineering', 70000), \
    (2, 'Bob', 'Sales', 50000), \
    (3, 'Charlie', 'Engineering', 60000), \
    (4, 'David', 'HR', 45000), \
    (5, 'Eve', 'Finance', 80000), \
    (6, 'Frank', 'Sales', 52000); \
    \
    CREATE TABLE Departments ( \
        dept_id INTEGER PRIMARY KEY, \
        dept_name TEXT, \
        location TEXT \
    ); \
    INSERT INTO Departments (dept_id, dept_name, location) VALUES \
    (1, 'Engineering', 'Bangalore'), \
    (2, 'Sales', 'Mumbai'), \
    (3, 'HR', 'Delhi'), \
    (4, 'Finance', 'Pune'), \
    (5, 'Support', 'Chennai'), \
    (6, 'Marketing', 'Hyderabad'); \
    \
    CREATE TABLE Products ( \
        product_id INTEGER PRIMARY KEY, \
        product_name TEXT, \
        price INTEGER, \
        stock INTEGER \
    ); \
    INSERT INTO Products (product_id, product_name, price, stock) VALUES \
    (1, 'Laptop', 75000, 10), \
    (2, 'Keyboard', 1500, 50), \
    (3, 'Mouse', 700, 80), \
    (4, 'Monitor', 12000, 20), \
    (5, 'Printer', 10000, 15), \
    (6, 'Scanner', 8000, 12); \
    \
    CREATE TABLE Students ( \
        student_id INTEGER PRIMARY KEY, \
        name TEXT, \
        class INTEGER \
    ); \
    INSERT INTO Students VALUES \
    (1, 'Amit', 10), \
    (2, 'Neha', 10), \
    (3, 'Ravi', 9), \
    (4, 'Sneha', 8), \
    (5, 'Vikas', 9), \
    (6, 'Priya', 10), \
    (7, 'Rohit', 9); \
    \
    CREATE TABLE Marks ( \
        mark_id INTEGER PRIMARY KEY, \
        student_id INTEGER, \
        subject TEXT, \
        score INTEGER, \
        FOREIGN KEY (student_id) REFERENCES Students(student_id) \
    ); \
    INSERT INTO Marks VALUES \
    (1, 1, 'Math', 85), \
    (2, 2, 'Science', 90), \
    (3, 3, 'Math', 70), \
    (4, 4, 'Science', 88), \
    (5, 5, 'Math', 78), \
    (6, 6, 'Science', 82); \
    \
    CREATE TABLE questions ( \
        id INTEGER PRIMARY KEY, \
        question_title VARCHAR(255), \
        description TEXT \
    ); \
    INSERT INTO questions (id, question_title, description) VALUES \
    (1, 'Find max salary', 'Write a SQL query to find the highest salary.'), \
    (2, 'List active users', 'Select all users who are active.'); \
"

# Set a working directory
WORKDIR /usr/src/app

# The command in docker-compose is `tail -f /dev/null`, so this container will just run and wait for `docker exec` commands.

