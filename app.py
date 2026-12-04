
import streamlit as st
import pandas as pd

from database import (
    create_table,
    add_student,
    get_students,
    update_student,
    delete_student
)

# Page configuration
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

# Initialize database
create_table()

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.stButton>button {
    width: 100%;
    border-radius: 8px;
    height: 42px;
    font-weight: bold;
}

h1 {
    color: #243b64;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🎓 Student Portal")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Student",
        "View Students",
        "Update Student",
        "Delete Student"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Student Record Management System")


# Fetch student records
students = get_students()

# Dashboard
if menu == "Dashboard":

    st.title("Student Management Dashboard")
    st.write("Manage and monitor student records.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Students", len(students))

    with col2:
        courses = set(s[3] for s in students)
        st.metric("Total Courses", len(courses))

    with col3:
        st.metric(
            "Average Age",
            round(sum(s[4] for s in students) / len(students), 1)
            if students else 0
        )

    st.markdown("---")
    st.subheader("Recent Student Records")

    if students:
        df = pd.DataFrame(
            students,
            columns=["ID", "Name", "Email", "Course", "Age", "Phone"]
        )
        st.dataframe(df.tail(5), use_container_width=True)
    else:
        st.info("No student records available.")


# Add Student
elif menu == "Add Student":

    st.title("➕ Add New Student")
    st.write("Enter student information below.")

    with st.form("add_form"):

        name = st.text_input("Student Name")
        email = st.text_input("Email Address")
        course = st.selectbox(
            "Select Course",
            ["CSE", "AIML", "ECE", "BBA", "BCA", "MBA"]
        )
        age = st.number_input("Age", min_value=16, max_value=100, value=18)
        phone = st.text_input("Phone Number")

        submit = st.form_submit_button("Add Student")

        if submit:
            if name.strip() and email.strip():
                add_student(name, email, course, age, phone)
                st.success("Student added successfully!")
                st.rerun()
            else:
                st.error("Please enter name and email.")


# View Students
elif menu == "View Students":

    st.title("📋 Student Records")

    search = st.text_input("Search by Name, Course or ID")

    if students:

        df = pd.DataFrame(
            students,
            columns=["ID", "Name", "Email", "Course", "Age", "Phone"]
        )

        if search:
            mask = (
                df.astype(str)
                .apply(lambda col: col.str.contains(
                    search, case=False, regex=False
                ))
                .any(axis=1)
            )
            df = df[mask]

        st.dataframe(df, use_container_width=True)

        st.write("Total records:", len(df))

    else:
        st.info("No student records found.")


# Update Student
elif menu == "Update Student":

    st.title("✏️ Update Student Details")

    if students:

        student_ids = [s[0] for s in students]

        selected_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        student = next(s for s in students if s[0] == selected_id)

        with st.form("update_form"):

            name = st.text_input("Student Name", value=student[1])
            email = st.text_input("Email", value=student[2])

            courses = ["CSE", "AIML", "ECE", "BBA", "BCA", "MBA"]

            course = st.selectbox(
                "Course",
                courses,
                index=courses.index(student[3])
                if student[3] in courses else 0
            )

            age = st.number_input(
                "Age",
                min_value=16,
                max_value=100,
                value=student[4]
            )

            phone = st.text_input("Phone", value=student[5] or "")

            submit = st.form_submit_button("Update Student")

            if submit:
                if name.strip() and email.strip():
                    update_student(
                        selected_id,
                        name,
                        email,
                        course,
                        age,
                        phone
                    )
                    st.success("Student updated successfully!")
                    st.rerun()
                else:
                    st.error("Name and email are required.")

    else:
        st.info("No student records available.")


# Delete Student
elif menu == "Delete Student":

    st.title("🗑️ Delete Student Record")

    if students:

        student_ids = [s[0] for s in students]

        selected_id = st.selectbox(
            "Select Student ID to Delete",
            student_ids
        )

        student = next(s for s in students if s[0] == selected_id)

        st.warning(
            f"Are you sure you want to delete {student[1]}?"
        )

        if st.button("Delete Student", type="primary"):
            delete_student(selected_id)
            st.success("Student deleted successfully!")
            st.rerun()

    else:
        st.info("No records available to delete.")
