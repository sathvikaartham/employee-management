-- ============================================
-- Employee Management Database
-- ============================================

CREATE DATABASE IF NOT EXISTS employee_management;
USE employee_management;

-- ============================================
-- USERS
-- ============================================

CREATE TABLE users (

    user_id INT AUTO_INCREMENT PRIMARY KEY,

    username VARCHAR(50) NOT NULL,

    email VARCHAR(100) UNIQUE NOT NULL,

    password VARCHAR(255) NOT NULL,

    role ENUM('ADMIN','EMPLOYEE','MANAGER') DEFAULT 'EMPLOYEE',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- ============================================
-- DEPARTMENTS
-- ============================================

CREATE TABLE departments (

    department_id INT AUTO_INCREMENT PRIMARY KEY,

    department_name VARCHAR(100) NOT NULL

);

-- ============================================
-- EMPLOYEES
-- ============================================

CREATE TABLE employees (

    employee_id INT AUTO_INCREMENT PRIMARY KEY,

    user_id INT NOT NULL,

    first_name VARCHAR(50) NOT NULL,

    last_name VARCHAR(50) NOT NULL,

    phone VARCHAR(20),

    department_id INT,

    joining_date DATE,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id),

    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)

);

-- ============================================
-- LEAVE REQUESTS
-- ============================================

CREATE TABLE leave_requests (

    leave_id INT AUTO_INCREMENT PRIMARY KEY,

    employee_id INT NOT NULL,

    leave_type VARCHAR(50),

    start_date DATE,

    end_date DATE,

    reason TEXT,

    status VARCHAR(20) DEFAULT 'Pending',

    applied_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id)

);

-- ============================================
-- INSERT DEPARTMENTS
-- ============================================

INSERT INTO departments (department_name)
VALUES
('IT'),
('HR'),
('Finance'),
('Marketing');

-- ============================================
-- INSERT USERS
-- ============================================

INSERT INTO users
(username,email,password,role)
VALUES

('Sathvika',
'sathvika@gmail.com',
'123456',
'ADMIN'),

('Rahul',
'rahul@gmail.com',
'123456',
'EMPLOYEE'),

('RahulV',
'rahulv@gmail.com',
'123456',
'EMPLOYEE');

-- ============================================
-- INSERT EMPLOYEES
-- ============================================

INSERT INTO employees
(user_id,first_name,last_name,phone,department_id,joining_date)
VALUES

(1,
'Sathvika',
'Artham',
'9876543210',
1,
'2026-07-10'),

(2,
'Rahul',
'Sharma',
'9876543211',
2,
'2026-07-10'),

(3,
'Rahul',
'Verma',
'9876500000',
3,
'2026-07-10');

-- ============================================
-- INSERT LEAVE REQUESTS
-- ============================================

INSERT INTO leave_requests
(employee_id,leave_type,start_date,end_date,reason,status)
VALUES

(1,
'Casual Leave',
'2026-07-15',
'2026-07-16',
'Personal Work',
'Approved'),

(2,
'Sick Leave',
'2026-07-18',
'2026-07-20',
'Fever',
'Pending');