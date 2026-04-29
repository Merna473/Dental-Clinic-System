-- 1. إنشاء قاعدة البيانات
CREATE DATABASE IF NOT EXISTS dental_clinic;
USE dental_clinic;

-- 2. جدول الموظفين (STAFF)
-- يمثل كل من يعمل في العيادة (دكتور، ممرض، موظف استقبال، إلخ)
CREATE TABLE STAFF (
    staff_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    role ENUM('Dentist', 'Nurse', 'Receptionist', 'Accountant', 'Admin') NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100),
    hire_date DATE
);

-- 3. جدول المرضى (PATIENT)
CREATE TABLE PATIENT (
    patient_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE,
    age INT,
    gender ENUM('Male', 'Female'),
    phone VARCHAR(20),
    email VARCHAR(100)
);

-- 4. جدول المواعيد (APPOINTMENT)
-- يربط المريض بالدكتور (Staff)
CREATE TABLE APPOINTMENT (
    appointment_id INT PRIMARY KEY AUTO_INCREMENT,
    patient_id INT,
    dentist_id INT, -- هنا بنربطه بـ staff_id اللي نوعه Dentist
    appointment_datetime DATETIME NOT NULL,
    reason TEXT,
    status VARCHAR(50), -- (Scheduled, Completed, No-show)
    FOREIGN KEY (patient_id) REFERENCES PATIENT(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (dentist_id) REFERENCES STAFF(staff_id) ON DELETE SET NULL
);

-- 5. جدول العلاج (TREATMENT)
-- يمثل الخدمات المقدمة خلال الموعد
CREATE TABLE TREATMENT (
    treatment_id INT PRIMARY KEY AUTO_INCREMENT,
    appointment_id INT,
    treatment_type VARCHAR(100),
    cost DECIMAL(10, 2),
    status VARCHAR(50),
    FOREIGN KEY (appointment_id) REFERENCES APPOINTMENT(appointment_id) ON DELETE CASCADE
);

-- 6. جدول الفواتير (INVOICE)
CREATE TABLE INVOICE (
    invoice_id INT PRIMARY KEY AUTO_INCREMENT,
    appointment_id INT,
    staff_id INT, -- الموظف اللي عمل الفاتورة (Accountant/Admin)
    total_amount DECIMAL(10, 2),
    payment_status ENUM('Paid', 'Unpaid', 'Partial'),
    payment_method VARCHAR(50), -- (Cash, Card, Insurance)
    FOREIGN KEY (appointment_id) REFERENCES APPOINTMENT(appointment_id) ON DELETE CASCADE,
    FOREIGN KEY (staff_id) REFERENCES STAFF(staff_id) ON DELETE SET NULL
);

-- 7. جدول الروشتات (PRESCRIPTION)
CREATE TABLE PRESCRIPTION (
    prescription_id INT PRIMARY KEY AUTO_INCREMENT,
    appointment_id INT,
    notes TEXT,
    FOREIGN KEY (appointment_id) REFERENCES APPOINTMENT(appointment_id) ON DELETE CASCADE
);

 
