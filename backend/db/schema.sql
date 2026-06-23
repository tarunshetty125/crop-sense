-- CropSense Database Schema
-- MySQL database for the crop recommendation platform

CREATE DATABASE IF NOT EXISTS cropsense;
USE cropsense;

-- ─── Users ──────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ─── Crop Predictions ───────────────────────────────────────────
CREATE TABLE IF NOT EXISTS crop_predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    nitrogen FLOAT NOT NULL,
    phosphorus FLOAT NOT NULL,
    potassium FLOAT NOT NULL,
    temperature FLOAT NOT NULL,
    humidity FLOAT NOT NULL,
    ph FLOAT NOT NULL,
    rainfall FLOAT NOT NULL,
    predicted_crop VARCHAR(100) NOT NULL,
    confidence FLOAT NOT NULL,
    top_3_crops JSON,
    model_used VARCHAR(50) DEFAULT 'random_forest',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ─── Fertilizer Predictions ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS fertilizer_predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    temperature FLOAT NOT NULL,
    humidity FLOAT NOT NULL,
    moisture FLOAT NOT NULL,
    soil_type VARCHAR(50) NOT NULL,
    crop_type VARCHAR(50) NOT NULL,
    nitrogen FLOAT NOT NULL,
    phosphorus FLOAT NOT NULL,
    potassium FLOAT NOT NULL,
    recommended_fertilizer VARCHAR(100) NOT NULL,
    confidence FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ─── Disease Detections ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS disease_detections (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    image_filename VARCHAR(255),
    detected_disease VARCHAR(100) NOT NULL,
    confidence FLOAT NOT NULL,
    severity VARCHAR(50),
    treatment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ─── Crop Encyclopedia ──────────────────────────────────────────
CREATE TABLE IF NOT EXISTS crops (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    scientific_name VARCHAR(150),
    category VARCHAR(50),
    season VARCHAR(50),
    avg_nitrogen FLOAT,
    avg_phosphorus FLOAT,
    avg_potassium FLOAT,
    avg_temperature FLOAT,
    avg_humidity FLOAT,
    avg_ph FLOAT,
    avg_rainfall FLOAT,
    description TEXT,
    growing_tips TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ─── User Farms ─────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS farms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    farm_name VARCHAR(100) NOT NULL,
    location VARCHAR(255),
    soil_type VARCHAR(50),
    area_acres FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
