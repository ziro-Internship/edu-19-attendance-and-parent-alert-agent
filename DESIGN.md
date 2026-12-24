
# Agent Design – Attendance & Parent Alert Agent (Day 5)

## 1. Project Overview

The Attendance & Parent Alert Agent is designed to help universities monitor student attendance and communicate attendance shortages to parents.

The system identifies students whose attendance is below the required 75%, calculates the number of additional classes required, drafts parent alerts and sends notifications after approval.

## 2. Agent Workflow

The agent follows these steps:

### Step 1: Fetch Attendance

Tool: fetch_attendance

- Retrieve student attendance records.
- Fetch student details and subject information.
- Validate attendance records.
- Identify students whose attendance is below 75%.

### Step 2: Calculate Shortfall

Tool: compute_shortfall

- Calculate current attendance percentage.
- Check whether attendance is below 75%.
- Calculate the additional classes needed to reach 75%.
- Return the shortfall information.

Formula:

classes_needed = max(0, ceil((0.75 * total_classes - attended_classes) / 0.25))

This assumes that the student attends every additional class.

### Step 3: Draft Parent Alert

Tool: draft_parent_alert

- Retrieve the relevant student information.
- Prepare a clear parent notification.
- Include attendance percentage.
- Include the number of additional classes needed.
- Avoid sending messages at this stage.

### Step 4: Mentor or HoD Approval

- Show the drafted alert to the assigned mentor or HoD.
- Allow the authorized person to review the message.
- Send only after explicit approval.
- Reject or edit incorrect messages.
- Record the approval status.

### Step 5: Send WhatsApp Template

Tool: send_whatsapp_template

- Verify that the alert has been approved.
- Check WhatsApp communication consent.
- Use an authorized WhatsApp message template.
- Simulate WhatsApp notification delivery during development.
- Do not send messages to real phone numbers.
- Require explicit approval before the simulated send.
- Check consent when a consent field is available.
- Record the simulated notification status.
- Enable real delivery only after authorized integration,
  verified contact details and consent validation.

## 3. Main Project Tools

The application contains four main tools:

1. fetch_attendance
2. compute_shortfall
3. draft_parent_alert
4. send_whatsapp_template

Each tool performs a separate task and should have its own unit tests.

## 4. Human Approval and Safety

Human approval is required before sending parent notifications.

The system must:

- Never send unapproved alerts.
- Check parent communication consent.
- Validate attendance information.
- Protect student and parent personal data.
- Maintain records of approval and notification status.
- Avoid duplicate notifications.
- Use simulated messaging during development and testing.
- Never send messages using synthetic placeholder phone numbers.

## 5. Error Handling

The application should handle:

- Missing student records.
- Invalid attendance values.
- Missing parent contact details.
- Missing WhatsApp consent.
- Failed notification delivery.
- Unauthorized approval attempts.

Errors should be recorded without exposing sensitive personal information.

## 6. Expected Outcome

The agent should reduce manual attendance monitoring and help mentors communicate attendance shortages to parents accurately and efficiently.

All parent notifications must pass through the mentor or HoD approval process before sending.
