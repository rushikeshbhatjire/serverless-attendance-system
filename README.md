\# Serverless Attendance System Using Face Recognition



\## 📌 Overview

This project implements a \*\*Serverless Attendance System\*\* using cloud-native services to automatically identify individuals from images and log attendance records. The system is fully event-driven and does not rely on traditional servers or on-premise infrastructure.



Images uploaded to cloud storage automatically trigger backend processing, where facial recognition is performed and attendance is recorded with a timestamp.



---



\## 🏗️ Architecture Summary



S3 (Image Upload)

→ AWS Lambda (Event Trigger)

→ AWS Rekognition (Face Matching)

→ Amazon DynamoDB (Attendance Logging)



The system follows a \*\*serverless, pay-as-you-go model\*\* and scales automatically.



---



\## ☁️ Cloud Platform \& Region

\- \*\*Provider:\*\* Amazon Web Services (AWS)

\- \*\*Region:\*\* ap-south-1 (Mumbai)



---



\## 🔧 Services Used



\### Amazon S3

\- `attendance-face-db` – Stores registered employee face images

\- `attendance-input` – Receives attendance images and triggers processing



\### AWS Lambda

\- Function Name: `attendance-handler`

\- Runtime: Python 3.12

\- Trigger: S3 ObjectCreated event



\### Amazon Rekognition

\- Collection Name: `attendance-collection`

\- Face Model Version: 7.0

\- Used for facial feature extraction and matching



\### Amazon DynamoDB

\- `employees` table – Maps employee IDs to Rekognition FaceIds

\- `attendance` table – Stores attendance logs with timestamps



---



\## 🧠 Core Logic



1\. Image uploaded to `attendance-input`

2\. S3 event triggers Lambda

3\. Lambda calls Rekognition to match face

4\. Employee identity resolved from DynamoDB

5\. Attendance status recorded (`PRESENT`, `NO\_MATCH`, `NO\_EMPLOYEE`)



---



\## 🧪 Testing \& Validation



\- Registered employee image → `PRESENT`

\- Unregistered person → `NO\_MATCH`

\- All events verified via DynamoDB entries and CloudWatch logs



---



\## ⚠️ Known Design Decisions



\- Browser-based UI was intentionally excluded due to CORS and security complexity.

\- Direct S3 uploads were used to ensure backend stability.

\- `AdministratorAccess` was attached to Lambda role for development simplicity.



---



\## 📈 Future Enhancements



\- Frontend UI using API Gateway and pre-signed URLs

\- Attendance analytics (daily/weekly reports)

\- Notification integration (SNS / Email)

\- IAM least-privilege hardening



---



\## 📂 Repository Contents



\- `lambda/` – AWS Lambda source code

\- `architecture/` – System architecture diagram

\- `screenshots/` – Implementation proof

\- `documentation/` – Full academic project report



---



\## 📄 License

This project is intended for academic and educational purposes.



