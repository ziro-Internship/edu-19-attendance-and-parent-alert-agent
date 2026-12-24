# Data Schema – Attendance & Parent Alert Agent (Day 3)

## 1. Students Table

Stores basic information about students.

| Field | Data Type | Description |
|---|---|---|
| student_id | STRING | Unique student identifier (Primary Key) |
| student_name | STRING | Full name of the student |
| roll_number | STRING | Student roll number |
| department | STRING | Department name |
| year | INTEGER | Current academic year |
| parent_id | STRING | Reference to Parents table |
| mentor_id | STRING | Reference to Mentors table |

## 2. Parents Table

Stores parent or guardian information.

| Field | Data Type | Description |
|---|---|---|
| parent_id | STRING | Unique parent identifier (Primary Key) |
| parent_name | STRING | Parent or guardian name |
| phone_number | STRING | Registered contact number |
| whatsapp_consent | BOOLEAN | Whether WhatsApp notifications are permitted |

## 3. Mentors Table

Stores faculty mentor information.

| Field | Data Type | Description |
|---|---|---|
| mentor_id | STRING | Unique mentor identifier (Primary Key) |
| mentor_name | STRING | Full name of the mentor |
| email | STRING | Mentor email address |
| department | STRING | Department handled by mentor |

## 4. Attendance Table

Stores student attendance information for each course or subject.

| Field | Data Type | Description |
|---|---|---|
| attendance_id | STRING | Unique attendance record identifier (Primary Key) |
| student_id | STRING | Reference to Students table |
| subject_name | STRING | Subject or course name |
| total_classes | INTEGER | Total classes conducted |
| attended_classes | INTEGER | Classes attended by the student |
| attendance_percentage | FLOAT | Attendance percentage |
| last_updated | DATETIME | Last attendance update timestamp |

## 5. Attendance Summary Table

Stores calculated attendance summaries for each student.

| Field | Data Type | Description |
|---|---|---|
| summary_id | STRING | Unique summary identifier (Primary Key) |
| student_id | STRING | Reference to Students table |
| total_classes | INTEGER | Total classes conducted |
| attended_classes | INTEGER | Total classes attended |
| attendance_percentage | FLOAT | Calculated attendance percentage |
| classes_needed | INTEGER | Additional consecutive classes required to reach 75% |
| attendance_status | STRING | Critical, Warning, or Safe |
| last_calculated | DATETIME | Date and time of calculation |

## 6. Alert Logs Table

Stores the history and status of parent notifications.

| Field | Data Type | Description |
|---|---|---|
| alert_id | STRING | Unique alert identifier (Primary Key) |
| student_id | STRING | Reference to Students table |
| parent_id | STRING | Reference to Parents table |
| attendance_percentage | FLOAT | Attendance percentage when alert was generated |
| message | TEXT | Drafted parent notification |
| approval_status | STRING | Pending, Approved, or Rejected |
| approved_by | STRING | Mentor or HoD who reviewed the alert |
| delivery_status | STRING | Not Sent, Sent, or Failed |
| created_at | DATETIME | Alert creation timestamp |
| sent_at | DATETIME | Notification sending timestamp |

## 7. Relationships

- One parent can be associated with multiple students.
- One mentor can supervise multiple students.
- One student can have multiple attendance records.
- One student can have attendance summary records.
- One student can have multiple alert logs.
- Each attendance record belongs to one student.
- Each alert log is associated with a student and parent.

## 8. Attendance Calculation

Attendance percentage:

attendance_percentage = (attended_classes / total_classes) * 100

Minimum required attendance is 75%.

Shortfall calculation:

classes_needed = max(0, ceil((0.75 * total_classes - attended_classes) / 0.25))

This calculation assumes the student attends every additional class.

Example:

- Total classes: 100
- Attended classes: 60
- Current attendance: 60%
- Additional classes needed: 60
- Attendance after attending all 60 additional classes: 75%

## 9. Data Validation Rules

- student_id must be unique.
- parent_id must reference an existing parent.
- mentor_id must reference an existing mentor.
- total_classes must be greater than zero.
- attended_classes must be between zero and total_classes.
- Attendance percentage must be between 0 and 100.
- Classes needed cannot be negative.
- Parent WhatsApp messages require appropriate consent and mentor or HoD approval.
- Alert logs must record approval and delivery status.
