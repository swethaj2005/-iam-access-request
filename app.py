import streamlit as st
import csv
import os
from datetime import datetime

# ---------------- APPLICATION CONFIGURATION ----------------

st.set_page_config(page_title="IAM Access Management")

st.title("IAM Access Request and Approval Workflow")

st.write(
    "A simulated Identity and Access Management system "
    "for employee access requests and approvals."
)

# ---------------- CSV FILE HEADERS ----------------

request_headers = [
    "request_id",
    "employee_name",
    "application",
    "request_type",
    "business_justification",
    "status",
    "manager_decision",
    "date"
]

audit_headers = [
    "request_id",
    "action",
    "performed_by",
    "date"
]

# ---------------- CREATE CSV FILES ----------------

if not os.path.exists("requests.csv"):
    with open("requests.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(request_headers)

if not os.path.exists("audit_log.csv"):
    with open("audit_log.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(audit_headers)


# ---------------- HELPER FUNCTIONS ----------------

def read_requests():
    with open("requests.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_requests(requests):
    with open("requests.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=request_headers
        )
        writer.writeheader()
        writer.writerows(requests)


def add_audit_log(request_id, action, performed_by):
    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("audit_log.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            request_id,
            action,
            performed_by,
            current_date
        ])


# ---------------- EMPLOYEE ACCESS REQUEST ----------------

st.header("Employee Access Request")

with st.form("access_request_form"):

    employee_name = st.text_input("Employee Name")

    application = st.selectbox(
        "Select Application",
        ["CRM", "Portfolio Viewer", "Trade Entry"]
    )

    request_type = st.selectbox(
        "Request Type",
        ["Grant", "Modify", "Remove"]
    )

    justification = st.text_area(
        "Business Justification",
        placeholder="Why do you need this access?"
    )

    submit = st.form_submit_button("Submit Request")

    if submit:

        if not employee_name.strip() or not justification.strip():

            st.error("Please fill in all the fields.")

        else:

            request_id = "REQ" + datetime.now().strftime("%Y%m%d%H%M%S")

            current_date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            requests = read_requests()

            # Avoid duplicate request IDs
            if any(r["request_id"] == request_id for r in requests):
                request_id += "1"

            new_request = {
                "request_id": request_id,
                "employee_name": employee_name.strip(),
                "application": application,
                "request_type": request_type,
                "business_justification": justification.strip(),
                "status": "Pending Approval",
                "manager_decision": "",
                "date": current_date
            }

            requests.append(new_request)

            save_requests(requests)

            add_audit_log(
                request_id,
                "Request Submitted",
                employee_name.strip()
            )

            st.success("Your access request was submitted successfully!")

            st.write("Request ID:", request_id)

            st.info("Current Status: Pending Approval")


# ---------------- MANAGER APPROVAL DASHBOARD ----------------

st.header("Manager Approval Dashboard")

st.write(
    "Managers can review and approve or reject employee access requests."
)

requests = read_requests()

pending_requests = [
    request for request in requests
    if request["status"].strip() == "Pending Approval"
]

if pending_requests:

    st.subheader("Pending Requests")

    selected_request = st.selectbox(
        "Select a request to review",
        pending_requests,
        format_func=lambda x: (
            f'{x["request_id"]} - '
            f'{x["employee_name"]} - '
            f'{x["application"]}'
        ),
        key="manager_request"
    )

    st.write("### Request Details")

    st.write("Employee:", selected_request["employee_name"])

    st.write("Application:", selected_request["application"])

    st.write("Request Type:", selected_request["request_type"])

    st.write(
        "Justification:",
        selected_request["business_justification"]
    )

    manager_name = st.text_input(
        "Manager Name",
        value="Manager"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Approve Request"):

            if not manager_name.strip():

                st.error("Please enter the manager name.")

            else:

                selected_id = selected_request["request_id"]

                for request in requests:

                    if request["request_id"] == selected_id:
                        request["status"] = "Approved"
                        request["manager_decision"] = manager_name.strip()

                save_requests(requests)

                add_audit_log(
                    selected_id,
                    "Request Approved",
                    manager_name.strip()
                )

                st.success("Request approved successfully!")

                st.rerun()

    with col2:

        if st.button("Reject Request"):

            if not manager_name.strip():

                st.error("Please enter the manager name.")

            else:

                selected_id = selected_request["request_id"]

                for request in requests:

                    if request["request_id"] == selected_id:
                        request["status"] = "Rejected"
                        request["manager_decision"] = manager_name.strip()

                save_requests(requests)

                add_audit_log(
                    selected_id,
                    "Request Rejected",
                    manager_name.strip()
                )

                st.warning("Request rejected.")

                st.rerun()

else:

    st.info("There are no pending access requests.")


# ---------------- IAM ADMIN DASHBOARD ----------------

st.header("IAM Admin Dashboard")

st.write(
    "IAM administrators can process manager-approved access requests."
)

requests = read_requests()

approved_requests = [
    request for request in requests
    if request["status"].strip() == "Approved"
]

if approved_requests:

    st.subheader("Approved Requests Waiting for Processing")

    selected_admin_request = st.selectbox(
        "Select an approved request",

        approved_requests,

        format_func=lambda x: (
            f'{x["request_id"]} - '
            f'{x["employee_name"]} - '
            f'{x["application"]}'
        ),

        key="admin_request"
    )

    st.write("### Request Details")

    st.write(
        "Employee:",
        selected_admin_request["employee_name"]
    )

    st.write(
        "Application:",
        selected_admin_request["application"]
    )

    st.write(
        "Request Type:",
        selected_admin_request["request_type"]
    )

    st.write(
        "Manager:",
        selected_admin_request["manager_decision"]
    )

    admin_name = st.text_input(
        "IAM Administrator Name"
    )

    if st.button("Process Access Request"):

        if not admin_name.strip():

            st.error("Please enter the IAM Administrator name.")

        else:

            selected_id = selected_admin_request["request_id"]

            for request in requests:

                if request["request_id"] == selected_id:
                    request["status"] = "Provisioned"

            save_requests(requests)

            add_audit_log(
                selected_id,
                "Access Provisioned",
                admin_name.strip()
            )

            st.success("Access request processed successfully!")

            st.rerun()

else:

    st.info("There are no approved requests waiting for processing.")


# ---------------- REQUEST SUMMARY ----------------

st.header("Access Request Summary")

requests = read_requests()

total_requests = len(requests)

pending_count = sum(
    1 for r in requests if r["status"] == "Pending Approval"
)

approved_count = sum(
    1 for r in requests if r["status"] == "Approved"
)

rejected_count = sum(
    1 for r in requests if r["status"] == "Rejected"
)

provisioned_count = sum(
    1 for r in requests if r["status"] == "Provisioned"
)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total", total_requests)

col2.metric("Pending", pending_count)

col3.metric("Approved", approved_count)

col4.metric("Rejected", rejected_count)

col5.metric("Provisioned", provisioned_count)


# ---------------- AUDIT LOG ----------------

st.header("Audit Log")

with open("audit_log.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    audit_records = list(reader)

if audit_records:

    st.dataframe(
        audit_records,
        use_container_width=True
    )

else:

    st.info("No audit records available.")