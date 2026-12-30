
# ==========================================
# PROJECT: SMART STUDY PLANNER
# DAY 1 - PYTHON PRACTICAL ASSIGNMENT
# ==========================================


# Function 1: Collect student information

def collect_student_details():

    print("\n===== SMART STUDY PLANNER =====")

    student_name = input("Enter Student Name: ")
    course = input("Enter Class / Course: ")
    subject = input("Enter Subject: ")
    exam_date = input("Enter Exam Date: ")

    # Convert input into a number
    study_hours = float(
        input("Enter Daily Available Study Hours: ")
    )

    weak_topic = input("Enter Your Weak Topic: ")

    return student_name, course, subject, exam_date, study_hours, weak_topic


# Function 2: Generate AI prompt

def generate_study_prompt(name, course, subject,
                          exam_date, hours, weak_topic, language):

    prompt = f"""
SMART STUDY PLANNER - GENERATED AI PROMPT

Act as an expert study planner.

STUDENT DETAILS:

Student Name: {name}
Course: {course}
Subject: {subject}
Exam Date: {exam_date}
Daily Study Time: {hours} Hours
Weak Topic: {weak_topic}

TASK:

Create a personalized study plan for this student.

INCLUDE:

1. Daily study timetable.
2. Topic-wise study schedule.
3. Practical exercises.
4. Revision plan.
5. Mock test.
6. Time management suggestions.
7. Special attention to the weak topic.

LANGUAGE:

Explain the complete study plan in {language}.

Make the study plan realistic and beginner-friendly.
"""

    return prompt


# Function 3: Main application

def main():

    # Collect student details
    name, course, subject, exam_date, hours, weak_topic = collect_student_details()

    # Validate study hours
    if hours < 1:
        print("\nWARNING: Your daily study hours are less than 1 hour.")
        print("Try to increase your study time for better preparation.")

    elif hours <= 0:
        print("\nERROR: Study hours must be greater than zero.")
        return

    else:
        print("\nYour daily study time is acceptable.")

    # Select output language
    print("\nSelect Output Language:")
    print("1. English")
    print("2. Hinglish")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        language = "Simple English"

    elif choice == "2":
        language = "Hinglish (Hindi + English)"

    else:
        print("Invalid language choice. Defaulting to English.")
        language = "Simple English"

    # Generate prompt
    prompt = generate_study_prompt(
        name, course, subject, exam_date,
        hours, weak_topic, language
    )

    # Display prompt
    print("\n====================================")
    print("GENERATED STUDY PLAN PROMPT")
    print("====================================")

    print(prompt)

    # Save prompt into text file
    with open("study_plan_prompt.txt", "w", encoding="utf-8") as file:
        file.write(prompt)

    print("\nSUCCESS: Study plan prompt saved successfully!")
    print("File Name: study_plan_prompt.txt")


# Execute application
if __name__ == "__main__":
    main()
