import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Task Manager", page_icon="📚", layout="centered")

st.title("📚 Student Task Manager")
st.write("A simple app to organize your study tasks and keep track of your progress.")

# Image and link
st.image(
    "https://images.unsplash.com/photo-1434030216411-0b793f4b417?auto=format&fit=crop&w=1000&q=80",
    caption="Stay organized and keep learning."
)
st.markdown("[Study tips for students](https://www.student.unsw.edu.au/study-tips)")

# Sidebar
st.sidebar.header("About")
st.sidebar.write("Use this page to add your study tasks and track what you have finished.")
student_name = st.sidebar.text_input("Your name", "Student")
st.sidebar.write(f"Welcome, **{student_name}**!")

# Keep tasks in session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.subheader("➕ Add a New Task")

with st.form("task_form"):
    task_name = st.text_input("Task name", placeholder="e.g. Study Chapter 2")
    subject = st.selectbox("Subject", ["Python", "Math", "Computer", "Other"])
    priority = st.radio("Priority", ["Low", "Medium", "High"], horizontal=True)
    due_date = st.date_input("Due date")
    submitted = st.form_submit_button("Add Task")

    if submitted:
        if task_name.strip():
            st.session_state.tasks.append({
                "Task": task_name.strip(),
                "Subject": subject,
                "Priority": priority,
                "Due Date": str(due_date),
                "Done": False
            })
            st.success("Task added successfully!")
        else:
            st.warning("Please enter a task name.")

st.divider()
st.subheader("📝 Your Tasks")

if st.session_state.tasks:
    completed_count = sum(task["Done"] for task in st.session_state.tasks)
    total_count = len(st.session_state.tasks)
    progress = completed_count / total_count

    st.write(f"Completed: {completed_count} out of {total_count}")
    st.progress(progress)

    for i, task in enumerate(st.session_state.tasks):
        with st.container(border=True):
            col1, col2 = st.columns([4, 1])
            with col1:
                st.write(f"**{task['Task']}**")
                st.caption(f"{task['Subject']} | Priority: {task['Priority']} | Due: {task['Due Date']}")
            with col2:
                is_done = st.checkbox("Done", value=task["Done"], key=f"done_{i}")
                st.session_state.tasks[i]["Done"] = is_done

    if st.button("Clear Completed Tasks"):
        st.session_state.tasks = [task for task in st.session_state.tasks if not task["Done"]]
        st.rerun()

    task_df = pd.DataFrame(st.session_state.tasks)
    csv_data = task_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Tasks (CSV)", data=csv_data, file_name="my_tasks.csv", mime="text/csv")
else:
    st.info("No tasks yet. Add your first task above!")

st.divider()
st.subheader("💬 Feedback")

with st.form("feedback_form"):
    feedback = st.text_area("What do you think about this app?")
    feedback_submit = st.form_submit_button("Send Feedback")
    if feedback_submit:
        if feedback.strip():
            st.success("Thank you for your feedback!")
        else:
            st.warning("Please write your feedback first.")

st.caption("Made with Python and Streamlit.")
