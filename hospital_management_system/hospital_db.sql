CREATE DATABASE hospital_db;

USE hospital_db;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100),
    password VARCHAR(100)
);

CREATE TABLE patients (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(20),
    disease VARCHAR(200),
    phone VARCHAR(20)
);

CREATE TABLE appointments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_name VARCHAR(100),
    doctor_name VARCHAR(100),
    appointment_date DATE,
    appointment_time TIME
);

CREATE TABLE prescriptions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_name VARCHAR(100),
    doctor_name VARCHAR(100),
    medicines TEXT,
    notes TEXT
);

CREATE TABLE billing (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_name VARCHAR(100),
    amount DECIMAL(10,2),
    payment_status VARCHAR(50)
);