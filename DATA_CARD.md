# Data Card – Attendance & Parent Alert Agent (Day 4)

## 1. Project Overview

The Attendance & Parent Alert Agent helps universities monitor student attendance and identify students whose attendance falls below the required 75%.

The system uses synthetic student, parent, mentor and attendance information to calculate attendance shortages and prepare parent alerts for faculty approval.

## 2. Dataset Summary

The current synthetic dataset was generated using Python and the Faker library.

| Dataset | Records | File |
|---|---:|---|
| Students | 50 | students.json |
| Parents | 50 | parents.json |
| Mentors | 5 | mentors.json |
| Attendance | 50 | attendance.json |

All records are fictional and intended only for development and testing.

## 3. Data Categories and Fields

### A. Student Data

File: `data/students.json`

| Field | Description |
|---|---|
| student_id | Unique student identification |
| name | Fictional student name |
| department | Student department |
| year | Current academic year |
| parent_id | Associated parent identification |
| mentor_id | Assigned faculty mentor |
| city | Student city |

### B. Parent Data

File: `data/parents.json`

| Field | Description |
|---|---|
| parent_id | Unique parent identification |
| name | Fictional parent or guardian name |
| phone | Synthetic placeholder contact number |
| preferred_language | Preferred notification language |

### C. Mentor Data

File: `data/mentors.json`

| Field | Description |
|---|---|
| mentor_id | Unique mentor identification |
| name | Fictional mentor name |
| department | Mentor department |

### D. Attendance Data

File: `data/attendance.json`

| Field | Description |
|---|---|
| attendance_id | Unique attendance record identification |
| student_id | Associated student identification |
| total_classes | Total classes conducted |
| attended_classes | Number of classes attended |

Attendance percentage is calculated using:

`(attended_classes / total_classes) * 100`

## 4. Data Sources and Generation

The current development dataset is generated using:

- Python.
- Faker library with the `en_IN` locale.
- Python random module for reproducible sample values.
- `scripts/generate_data.py` for dataset generation.

The generated records include fictional Indian names, departments, cities, academic years, parent details, mentor assignments and attendance counts.

The dataset can be regenerated using:

`py scripts/generate_data.py --rows 50`

The generator uses a default random seed of 42.

The original `data/sample.json` is separate from these attendance datasets and is not used as the current attendance dataset.

## 5. Data Relationships

- Each student has a unique student ID.
- Each student is associated with a parent ID.
- Each student is assigned a mentor ID.
- Each attendance record references a student ID.
- Mentor IDs are shared among assigned students.

These relationships allow the agent to connect student attendance information with the corresponding parent and mentor records.

## 6. Data Usage

The dataset supports:

- Identifying students with attendance below 75%.
- Calculating attendance percentages.
- Calculating additional classes needed to reach 75%.
- Identifying the associated parent and mentor.
- Drafting parent notification messages.
- Supporting mentor or HoD approval before notifications.
- Testing attendance classification and alert workflows.

## 7. Data Quality and Validation

The application should validate:

- Student IDs, parent IDs and mentor IDs must be unique within their respective datasets.
- Student references to parents and mentors must exist.
- Attendance records must reference existing students.
- Total classes must be greater than zero.
- Attended classes must be between zero and total classes.
- Calculated attendance percentages must be between 0 and 100.

Invalid or incomplete records should be flagged instead of generating alerts.

## 8. Privacy and Security

- Use synthetic data during development and testing.
- Do not use actual student or parent information without institutional authorization.
- Restrict access to authorized faculty members.
- Protect contact information.
- Obtain appropriate permission before real WhatsApp communication.
- Require mentor or HoD approval before sending alerts.
- Do not expose personal information in application logs.
- Never commit passwords, API keys or real student records to GitHub.

**Important:** The generated phone numbers are placeholders, not verified contact numbers. The current dataset does not include a WhatsApp consent field. Real notification delivery must not be enabled using these sample records.

## 9. Data Limitations

- Synthetic data does not represent actual university records.
- Attendance records must be updated regularly in a real deployment.
- Parent contact numbers are not verified.
- WhatsApp consent is not currently represented in the generated dataset.
- Real WhatsApp delivery requires an authorized messaging integration.
- The current dataset uses one attendance summary record per student rather than individual subject-wise attendance records.

## 10. Expected Outcome

The synthetic dataset provides a foundation for developing and testing the Attendance & Parent Alert Agent. It enables the system to identify attendance shortages, calculate additional classes needed, prepare parent alerts and support faculty approval before communication.