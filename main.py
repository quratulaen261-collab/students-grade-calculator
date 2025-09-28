import streamlit as st

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B+"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C+"
    elif average >= 40:
        return "C"
    else:
        return "F"

st.title("Student Grade Calculator")

st.write("Enter marks for 5 subjects below:")

marks = []
for i in range(5):
    score = st.number_input(f"Subject {i+1} Marks:", min_value=0.0, max_value=100.0, step=1.0)
    marks.append(score)

if st.button("Calculate Grade"):
    total = sum(marks)
    average = total / 5
    grade = calculate_grade(average)

    st.subheader("Result")
    st.write(f"Total Marks: {total:.2f}")
    st.write(f"Average: {average:.2f}")
    st.success(f"Grade: {grade}")