import streamlit as st
import functions_2

todos = functions_2.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions_2.write_todos(todos)

st.title("Todo App")
st.subheader("This is my app todo")

# Dùng enumerate để tạo key duy nhất cho mỗi checkbox
for i, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=f"todo_{i}")
    if checkbox:
        todos.pop(i)
        functions_2.write_todos(todos)
        del st.session_state[f"todo_{i}"]
        st.rerun()

st.text_input(
    label="Nhập việc muốn thêm",
    placeholder="nhập việc muốn thêm",
    on_change=add_todo,
    key='new_todo'
)

print("hi")
