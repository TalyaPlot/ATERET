CREATE DATABASE IF NOT EXISTS mechina_db;
USE mechina_db;

CREATE TABLE IF NOT EXISTS candidates (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    identity_number VARCHAR(15) UNIQUE,
    email VARCHAR(100),
    school VARCHAR(100),
    status ENUM('coordination', 'scheduled', 'followup', 'payment', 'closed') DEFAULT 'coordination',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);