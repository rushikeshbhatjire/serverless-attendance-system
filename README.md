# Serverless Attendance System Using Face Recognition

## Overview

This project implements a **serverless, event-driven attendance management system** using cloud-native services. The system automatically identifies individuals from uploaded images and records attendance with timestamps, without requiring any dedicated servers or on-premise infrastructure.

The solution is designed using managed cloud services to ensure scalability, reliability, and minimal operational overhead. It demonstrates how artificial intelligence and serverless computing can be combined to automate real-world administrative processes.

---

## Problem Statement

Traditional attendance systems rely on manual processes or physical biometric devices, which are prone to errors, proxy attendance, hygiene concerns, and scalability limitations. Hardware-based systems also require regular maintenance and incur high upfront costs.

This project addresses these challenges by implementing a **cloud-based attendance system** that:
- Eliminates the need for physical devices
- Prevents proxy attendance
- Scales automatically with usage
- Operates on a pay-as-you-go cost model

---

## Solution Architecture

The system follows a **serverless and event-driven architecture**:

1. An image is uploaded to an Amazon S3 bucket.
2. The upload event triggers an AWS Lambda function.
3. The Lambda function uses Amazon Rekognition to perform facial recognition.
4. The identified face is mapped to an employee record stored in DynamoDB.
5. Attendance is recorded with a timestamp and status.

This architecture removes the need for long-running servers and ensures automatic scaling.

---

## Cloud Platform and Region

- **Cloud Provider:** Amazon Web Services (AWS)
- **Region:** ap-south-1 (Mumbai)

---

## Services Used

### Amazon S3
- `attendance-face-db`: Stores registered employee face images.
- `attendance-input`: Receives attendance images and triggers processing.

### AWS Lambda
- **Function Name:** `attendance-handler`
- **Runtime:** Python 3.12
- **Trigger:** S3 ObjectCreated event
- Executes the core attendance processing logic.

### Amazon Rekognition
- **Collection Name:** `attendance-collection`
- **Model Version:** 7.0
- Used for facial feature extraction and face matching.

### Amazon DynamoDB
- `employees` table: Maps employee IDs to Rekognition FaceIds.
- `attendance` table: Stores immutable attendance records with timestamps.

---

## Core Workflow

1. Employee face images are indexed into a Rekognition collection.
2. Attendance images are uploaded to the input S3 bucket.
3. Lambda is triggered automatically by the upload event.
4. Rekognition searches for a matching face.
5. Attendance status is determined:
   - `PRESENT` – Registered employee matched
   - `NO_MATCH` – Face detected but not registered
   - `NO_EMPLOYEE` – Face matched but not mapped to an employee
6. Attendance data is stored in DynamoDB.

---

## Implementation Highlights

- Fully serverless architecture with no EC2 instances.
- Event-driven execution using S3 notifications.
- NoSQL database design optimized for write-heavy workloads.
- Clear separation between registration data and attendance logs.
- Designed for simplicity and academic demonstration while remaining industry-relevant.

---

## Testing and Validation

The system was tested using multiple scenarios:
- Registered employee images resulted in `PRESENT` status.
- Unregistered images resulted in `NO_MATCH`.
- All executions were verified through DynamoDB entries and CloudWatch logs.

Latency from image upload to attendance record creation averaged between 1.5 and 2.5 seconds.

---

## Design Decisions

- A browser-based UI was intentionally excluded due to CORS and security complexity.
- Image uploads are performed directly to S3 to ensure backend stability.
- Broad IAM permissions were used during development to avoid configuration blockers; these can be restricted in production.

---

## Advantages

- Automatic scaling with zero server management.
- Cost-efficient pay-per-use model.
- High availability and fault tolerance.
- Minimal maintenance overhead.

---

## Limitations

- Accuracy depends on image quality and lighting conditions.
- Cold start latency may occur after periods of inactivity.
- Facial data storage requires compliance with privacy regulations.

---

## Future Enhancements

- Web or mobile frontend using API Gateway and pre-signed URLs.
- Attendance analytics and reporting (daily/weekly summaries).
- Notification integration using Amazon SNS.
- IAM role hardening following least-privilege principles.
- Liveness detection to prevent spoofing.

---

## Repository Structure

