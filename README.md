# IAM Access Request and Approval Workflow

## Project Overview
This project is a simulated Identity and Access Management (IAM) workflow that allows employees to request application access, managers to approve or reject requests, and IAM administrators to process approved requests.

## Features
- Employee access request submission
- Manager approval and rejection dashboard
- IAM administrator processing dashboard
- Access request status tracking
- Audit log to record workflow activities
- CSV-based data storage

## Technologies Used
- Python
- Streamlit
- Pandas
- CSV
- Git and GitHub

## Workflow
1. Employee submits an application access request.
2. Manager reviews the request.
3. Manager approves or rejects the request.
4. IAM administrator processes approved requests.
5. The system updates the request status and records actions in the audit log.

## Application Access Options
- CRM
- Portfolio Viewer
- Trade Entry

## Request Types
- Grant
- Modify
- Remove

## Request Statuses
- Pending Approval
- Approved
- Rejected
- Provisioned

## Project Structure
```text
iam-access-request/
│
├── app.py
├── requests.csv
├── audit_log.csv
└── README.md
```

## How to Run the Project

1. Install Python.
2. Install the required packages:

```bash
pip install streamlit pandas
```

3. Navigate to the project folder:

```bash
cd iam-access-request
```

4. Run the application:

```bash
streamlit run app.py
```

## Note
This is an educational IAM workflow simulation. Access provisioning is represented through application status updates and CSV records; it does not connect to real enterprise applications.

## Author
Swetha J