# Campus Computer Lab Help Desk
## CS-117 Open-Ended Lab Report

**Group members:** Aminah Ahmad Khan, Mishmal Umar  
**Course:** CS-117 Introduction to ICT (Class 2K26-CS16)  
**Project:** Campus Computer Lab Help Desk  
**Date:** December 21, 2026

---

## 1. Website Design and Why We Chose It

We created a one-page website called **Campus Computer Lab Help Desk** (`index.html`) and served it locally with Python's built-in HTTP server (`python -m http.server 8000`) at `http://localhost:8000`. Its purpose is to explain how students can report problems with computers, printers, and other laboratory equipment.

The page includes:
- A heading and a short introduction to the help desk.
- A computer-laboratory image (`lab.jpg`).
- Numbered instructions explaining how to report a problem.
- A list of information students should provide (Device ID, device type, description, and fictional name/student ID).
- A safety notice advising students to contact lab staff instead of trying to repair damaged equipment themselves.
- Lab staff contact information and lab hours (Monday–Friday, 9:00 AM–5:00 PM).

We used a separate CSS file (`style.css`) to style the page with a clear header, white card-style content sections, readable text, and a footer. Separating HTML and CSS makes the layout easier to maintain and update.

## 2. Screenshots of the HTTP 200 and HTTP 404 Requests

**HTTP 200 — Successful request**

We opened `http://localhost:8000/` while the local Python web server was running. The page loaded successfully, and the Network panel recorded `200 OK` (`Content-Type: text/html`, `Content-Length: 1944`).

![HTTP 200 OK Network Panel](screenshots/Screenshot%202026-12-21%20at%202.58.36%20PM.jpg)

**HTTP 404 — Missing resource**

To test an unsuccessful request, we opened `http://localhost:8000/missing-file.html`. The server returned `404 File not found` (`Content-Length: 469`, `Content-Type: text/html;charset=utf-8`).

![HTTP 404 Network Panel](screenshots/Screenshot%202026-12-21%20at%203.02.45%20PM.jpg)

A 404 response does not mean that the server is down. It means the server is up and responding, while the requested resource does not exist at that path.

## 3. Data Cleaning Decisions and SQL Query Results

### Data cleaning decisions

We saved the starter data in `devices_raw.csv`, cleaned it, and saved the result in `devices_clean.csv`.

| Problem in raw data | Cleaning decision |
|---|---|
| Extra spaces around ` desktop ` | Removed leading and trailing spaces |
| Inconsistent capitalization (`desktop`, `LAPTOP`, `ROUTER`) | Standardized to title case (`Desktop`, `Laptop`, `Router`) |
| Lowercase status (`active`) | Standardized to `Active` |
| Duplicate device ID `D203` | Kept one unique record per device ID |
| Missing status in duplicate `D203` | Kept `Repair` from the complete `D203` record |

We imported `devices_clean.csv` into SQLite (`campus_devices.db`) as table `devices`.

### SQL questions, queries and results

**Question 1: Which devices need repair?**

```sql
SELECT *
FROM devices
WHERE status = 'Repair';
```

| Device ID | Device Type | Status | Assigned To |
|---|---|---|---|
| D203 | Printer | Repair | Lab A |
| D206 | Desktop | Repair | Bilal |

**Question 2: How many devices are there of each type?**

```sql
SELECT device_type, COUNT(*) AS total_devices
FROM devices
GROUP BY device_type;
```

| Device Type | Total Devices |
|---|---:|
| Desktop | 2 |
| Laptop | 2 |
| Printer | 1 |
| Router | 1 |

**Question 3: Which devices are currently active?**

```sql
SELECT *
FROM devices
WHERE status = 'Active';
```

| Device ID | Device Type | Status | Assigned To |
|---|---|---|---|
| D201 | Laptop | Active | Ali |
| D202 | Desktop | Active | Sara |
| D204 | Laptop | Active | Hina |

## 4. Program Test Cases

The Python script (`backup_estimator.py`) calculates the total backup size, converts available storage to MB, estimates the backup time based on transfer speed, and checks whether sufficient storage is available.

| Test             | Input                                                                                      | Predicted Result                                                        | Actual Result                                                                                                                                                                       |
| :--------------- | :----------------------------------------------------------------------------------------- | :---------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Normal input** | 3 files: `100`, `200`, `300` MB<br>Storage: `2` GB<br>Speed: `10` Mbps                      | Size: `600.0 MB`, Storage: `2048.0 MB`, Time: `480.0 s`, Backup fits    | Total size: `600.0 MB`, Available: `2048.0 MB`, Time: `480.0 seconds`. Output: *"Backup can be completed successfully. Sufficient storage will remain."*                           |
| **Invalid input** | 2 files: first entered as `0` MB (then `100` & `200` MB)<br>Storage: `1` GB<br>Speed: `10` Mbps | Reject invalid value (`0`) and prompt again                             | Printed *"File size must be greater than zero."* and re-prompted. After valid inputs (`100`, `200` MB): `300.0 MB`, Available: `1024.0 MB`, Time: `240.0 seconds`, sufficient storage. |

**Additional feature:** Input validation loops (`while` loops) that reject zero or negative values for both the number of files and individual file sizes, plus a storage sufficiency check that reports whether the backup can be completed.

## 5. Cloud and Virtual Machine Plan

We divided the project components across local storage, cloud storage, and a virtual machine:

- **Local computer:** Working device records (easy and quick access) and the main SQLite database (direct staff access).
- **Cloud:** Backup copy of the CSV and database files to protect against data loss.
- **Virtual machine:** Linux testing environment to allow safe testing without affecting the main computer.

### Cloud Service Models

| Service                          | Service Model                       | Purpose                            |
| :------------------------------- | :---------------------------------- | :--------------------------------- |
| Google Drive                     | SaaS (Software as a Service)        | Store backup files                 |
| Microsoft Azure Virtual Machines | IaaS (Infrastructure as a Service)  | Run a Linux virtual machine        |
| Google App Engine                | PaaS (Platform as a Service)        | Host an application if required    |

**View-only file sharing:** A fictional file (`Lab_Backup_Info.txt`) was shared with view-only access, and the access was subsequently removed.

### Risk Table

| Risk                             | Mitigation                                                                                              |
| :------------------------------- | :------------------------------------------------------------------------------------------------------ |
| Unauthorized access              | Strong passwords, view-only sharing permissions, and revoking access when no longer needed              |
| Data loss                        | Regular backups of CSV and database files to Google Drive                                               |
| Service or internet unavailability | Keep working device records and the main SQLite database locally so staff can continue working offline |

---

## 6. One Problem Faced, How We Solved It, and What We Would Improve

While importing `devices_clean.csv` into DB Browser for SQLite, the first import treated the header row as data and created generic column names (`field1`–`field4`), breaking queries on `status`. We re-imported with column headers enabled and verified `device_id`, `device_type`, `status`, and `assigned_to`. For future improvement, we would add an online ticket submission form and a staff status-update view.