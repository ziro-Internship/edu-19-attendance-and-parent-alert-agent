# Problem & Users (Day 2)

## Project Name
Attendance & Parent Alert Agent for Universities

## Who Uses This Agent

This agent is designed for universities and colleges to monitor student attendance and communicate attendance-related concerns to parents.

The main users are:

1. Students – Students whose attendance needs to be monitored.
2. Parents – Parents or guardians who receive attendance alerts.
3. Mentors – Faculty members who monitor student attendance and review alerts.
4. Head of Department (HoD) – Department heads who approve important parent notifications.

The system is intended for institutions that manage attendance records for multiple students across different classes and departments.

## Their Pain Today

Many institutions monitor attendance manually using spreadsheets or attendance management systems.

This creates several problems:

- Mentors spend time checking attendance records student by student.
- Students with attendance below 75% may not receive early warnings.
- Calculating the number of additional classes needed is time-consuming.
- Parents may not be informed about attendance shortages on time.
- Sending individual messages manually increases workload.
- Manual calculations and communication can lead to mistakes.

## User Stories

1. As a mentor, I want to fetch student attendance records so that I can monitor attendance easily.

2. As a mentor, I want to calculate attendance shortfalls so that I can identify students below 75%.

3. As a parent, I want to receive attendance alerts so that I can take action to improve my child's attendance.

4. As a HoD, I want to review and approve parent alerts so that incorrect messages are not sent.

5. As an administrator, I want attendance notifications to be recorded so that communication can be tracked.

## What Success Looks Like

The project aims to:

- Identify students whose attendance is below 75%.
- Calculate the additional classes required to reach 75% attendance.
- Generate clear and accurate parent alert messages.
- Require mentor or HoD approval before sending notifications.
- Reduce manual attendance checking and message preparation.
- Maintain records of generated and approved alerts.

### Proposed Success Metrics

1. 100% of valid test attendance records should be processed correctly.
2. Shortfall calculations should pass all defined unit tests.
3. Every generated parent alert should contain the correct student and attendance information.
4. No parent notification should be sent without approval.
5. All four project tools should have individual tests.