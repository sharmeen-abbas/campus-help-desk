-- Database: devices.db   Table: devices(device_id PK, device_type, status, assigned_to)

-- Q1: Which devices need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Q2: How many devices of each type do we have?
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type
ORDER BY total DESC, device_type;

-- Q3: Which devices are currently Active, and who uses them?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active'
ORDER BY device_id;
