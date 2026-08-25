# The Tables Creation 
USE Clinic_Management_System;
-- The Users Table (Doctor/ Secretary/ Xray Tech/ Admin)
CREATE TABLE Users( --
	id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('Doctor', 'Secretary', 'Xray Tech', 'Admin') NOT NULL
);
-- The Patients Table
CREATE TABLE Patients(  --
	id INT AUTO_INCREMENT PRIMARY KEY,
    FName VARCHAR(25) NOT NULL,
    MName VARCHAR(25) NOT NULL,
	LName VARCHAR(25) NOT NULL,
    date_of_birth DATE NOT NULL,
    gender ENUM('Male', 'Female') NOT NULL,
    phone_number VARCHAR(11) NOT NULL
);
-- Pricing Policy
CREATE TABLE Pricing_Policy(
	id INT AUTO_INCREMENT PRIMARY KEY,
    type ENUM('Examination', 'Follow Up') NOT NULL,
    insurance ENUM('Insurance1', 'Insurance2', 'Insurance3') NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    isActive BOOLEAN NOT NULL,
	CONSTRAINT unique_type_insurance UNIQUE(type, insurance)
);
-- The Appointments Table
CREATE TABLE Appointments( --
	id INT AUTO_INCREMENT PRIMARY KEY,
    date DATETIME DEFAULT CURRENT_TIMESTAMP,
    price DECIMAL(10, 2) NOT NULL,
    status ENUM('Waiting', 'In Progress', 'Hold', 'Completed', 'Cancelled'),
    queue_number INT NOT NULL, -- Assigned dynamically on check-in
    patientID INT NOT NULL,
    FOREIGN KEY (patientID) REFERENCES Patients(id),
    pricing_policy_ID INT NOT NULL,
    FOREIGN KEY (pricing_policy_ID) REFERENCES Pricing_Policy(id) -- Instead of keeping the appointment type and support in both Appointment and Pricing Rules tables
);
-- The Clinical Note Table
CREATE TABLE Clinical_Notes(  --
	id INT AUTO_INCREMENT PRIMARY KEY,
    appointmentID INT NOT NULL UNIQUE ,
    FOREIGN KEY (appointmentID) REFERENCES Appointments(id),
    date DATETIME DEFAULT CURRENT_TIMESTAMP,
    chiefcomplaint TEXT, -- (CC) What the patient says
    affected_body_part VARCHAR(100) NOT NULL,
    diagnosis TEXT NOT NULL,
    treatment_plan TEXT NOT NULL,
    recovery_stage VARCHAR(100) NOT NULL
);
-- Creating the Prescriptions  table --
CREATE TABLE Prescriptions ( --
	id INT PRIMARY KEY AUTO_INCREMENT,
    date DATETIME DEFAULT CURRENT_TIMESTAMP,
    prescription_details TEXT,
    appointmentID INT NOT NULL,
    FOREIGN KEY (appointmentID) REFERENCES Appointments(id)
);
-- Creating the Medical Tests table
CREATE TABLE Xray (
	id INT PRIMARY KEY AUTO_INCREMENT,
	appointmentID INT NOT NULL,
    FOREIGN KEY (appointmentID) REFERENCES Appointments(id),
    date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status ENUM('Requested', 'Pending Results', 'Completed') NOT NULL DEFAULT 'Requested',
    attachmentURL VARCHAR(2048),
    report TEXT 
);