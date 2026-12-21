
-- Query 1: Show all devices that need repair

SELECT *
FROM devices
WHERE status = 'Repair';


-- Query 2: Count devices according to their type

SELECT device_type, COUNT(*) AS total_devices
FROM devices
GROUP BY device_type;


-- Query 3: Show all active devices

SELECT *
FROM devices
WHERE status = 'Active';
