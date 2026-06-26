-- =====================================================
-- Smart Home Control Platform - Database Initialization
-- =====================================================

CREATE DATABASE IF NOT EXISTS smart_home
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE smart_home;

-- =====================================================
-- 1. User Table
-- =====================================================
CREATE TABLE IF NOT EXISTS sys_user (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    avatar VARCHAR(500),
    role VARCHAR(20) NOT NULL DEFAULT 'user' COMMENT 'admin / user',
    status TINYINT NOT NULL DEFAULT 1 COMMENT '1=active, 0=disabled',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 2. Room Table
-- =====================================================
CREATE TABLE IF NOT EXISTS room (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    icon VARCHAR(100),
    user_id BIGINT NOT NULL,
    sort_order INT DEFAULT 0,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id),
    CONSTRAINT fk_room_user FOREIGN KEY (user_id) REFERENCES sys_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 3. Device Table
-- =====================================================
CREATE TABLE IF NOT EXISTS device (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    type VARCHAR(20) NOT NULL COMMENT 'light/switch/thermostat/sensor/camera/curtain',
    room_id BIGINT,
    icon VARCHAR(100),
    status VARCHAR(20) NOT NULL DEFAULT 'offline' COMMENT 'online/offline',
    power VARCHAR(10) NOT NULL DEFAULT 'off' COMMENT 'on/off',
    attributes JSON DEFAULT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_room_id (room_id),
    INDEX idx_type (type),
    INDEX idx_status (status),
    CONSTRAINT fk_device_room FOREIGN KEY (room_id) REFERENCES room(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 4. Scene Table
-- =====================================================
CREATE TABLE IF NOT EXISTS scene (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    icon VARCHAR(100),
    user_id BIGINT NOT NULL,
    is_auto TINYINT(1) NOT NULL DEFAULT 0,
    status TINYINT NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id),
    CONSTRAINT fk_scene_user FOREIGN KEY (user_id) REFERENCES sys_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 5. Scene Rule Table
-- =====================================================
CREATE TABLE IF NOT EXISTS scene_rule (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    scene_id BIGINT NOT NULL,
    trigger_type VARCHAR(20) NOT NULL COMMENT 'manual/time/sensor',
    trigger_condition JSON DEFAULT NULL,
    actions JSON DEFAULT NULL,
    INDEX idx_scene_id (scene_id),
    CONSTRAINT fk_rule_scene FOREIGN KEY (scene_id) REFERENCES scene(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 6. Energy Record Table
-- =====================================================
CREATE TABLE IF NOT EXISTS energy_record (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    device_id BIGINT NOT NULL,
    power_usage DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    recorded_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_device_recorded (device_id, recorded_at),
    CONSTRAINT fk_energy_device FOREIGN KEY (device_id) REFERENCES device(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 7. Alert Record Table
-- =====================================================
CREATE TABLE IF NOT EXISTS alert_record (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    device_id BIGINT,
    type VARCHAR(50) NOT NULL,
    message TEXT NOT NULL,
    level VARCHAR(20) NOT NULL DEFAULT 'info' COMMENT 'info/warning/error',
    is_read TINYINT(1) NOT NULL DEFAULT 0,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_device_id (device_id),
    INDEX idx_is_read (is_read),
    INDEX idx_created_at (created_at),
    CONSTRAINT fk_alert_device FOREIGN KEY (device_id) REFERENCES device(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- 8. Device Knowledge Table
-- =====================================================
CREATE TABLE IF NOT EXISTS device_knowledge (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    device_type VARCHAR(50) NOT NULL,
    title VARCHAR(200) NOT NULL,
    content TEXT,
    embedding_id VARCHAR(100),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- Seed Data: Default Admin User
-- Password: admin123 (bcrypt hash)
-- =====================================================
INSERT INTO sys_user (username, password_hash, email, role, status) VALUES
('admin', '$2b$12$LJ3m4ys3GZfnYMz8kVsKaOTSxwGHLfE3VZ8HGXSqZnQKGpUs5MlGm', 'admin@smarthome.com', 'admin', 1);

-- =====================================================
-- Seed Data: Sample Rooms for admin (user_id=1)
-- =====================================================
INSERT INTO room (name, icon, user_id, sort_order) VALUES
('客厅', 'living-room', 1, 1),
('主卧', 'bedroom', 1, 2),
('厨房', 'kitchen', 1, 3),
('书房', 'study', 1, 4);

-- =====================================================
-- Seed Data: Sample Devices
-- =====================================================
INSERT INTO device (name, type, room_id, icon, status, power, attributes) VALUES
('客厅主灯', 'light', 1, 'light', 'online', 'on', '{"brightness": 80, "color": "#FFD700"}'),
('客厅窗帘', 'curtain', 1, 'curtain', 'online', 'off', '{"position": 0}'),
('卧室灯', 'light', 2, 'light', 'online', 'off', '{"brightness": 50, "color": "#FFFFFF"}'),
('卧室空调', 'thermostat', 2, 'thermostat', 'online', 'off', '{"temperature": 26, "mode": "cool"}'),
('厨房灯', 'light', 3, 'light', 'online', 'on', '{"brightness": 100, "color": "#FFFFFF"}'),
('厨房传感器', 'sensor', 3, 'sensor', 'online', 'on', '{"temperature": 28, "humidity": 65, "motion": false}'),
('书房灯', 'light', 4, 'light', 'offline', 'off', '{"brightness": 60, "color": "#FFFFFF"}'),
('书房摄像头', 'camera', 4, 'camera', 'online', 'on', '{"stream_url": "", "recording": false}'),
('大门开关', 'switch', 1, 'switch', 'online', 'off', '{}');
