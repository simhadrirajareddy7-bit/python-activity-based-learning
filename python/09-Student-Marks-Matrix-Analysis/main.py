
# Student Marks Matrix Analysis
# Case Study 42

print("====================================")
print("     STUDENT MARKS MATRIX ANALYSIS")
print("====================================")

# Get number of students
students_count = int(input("Enter number of students: "))

# Get number of subjects
subjects_count = int(input("Enter number of subjects: "))

if students_count <= 0 or subjects_count <= 0:
    print("Error: Students and subjects must be greater than zero.")

else:
    student_names = []
    subject_names = []
    marks_matrix = []

    # Read student names
    print("\nEnter student names:")
    for i in range(students_count):
        name = input("Student " + str(i + 1) + ": ")
        student_names.append(name)

    # Read subject names
    print("\nEnter subject names:")
    for j in range(subjects_count):
        subject = input("Subject " + str(j + 1) + ": ")
        subject_names.append(subject)

    # Read marks and create matrix
    print("\nEnter marks out of 100:")

    valid_input = True

    for i in range(students_count):
        row = []
        print("\nMarks for", student_names[i])

        for j in range(subjects_count):
            mark = float(input(subject_names[j] + ": "))

            if mark < 0 or mark > 100:
                print("Invalid marks! Enter marks from 0 to 100.")
                valid_input = False
                break

            row.append(mark)

        if not valid_input:
            break

        marks_matrix.append(row)

    if valid_input:

        # Display marks matrix
        print("\n========== MARKS MATRIX ==========")

        print("Student", end="\t")
        for subject in subject_names:
            print(subject, end="\t")
        print()

        for i in range(students_count):
            print(student_names[i], end="\t")
            for j in range(subjects_count):
                print(marks_matrix[i][j], end="\t")
            print()

        # Calculate student-wise statistics
        student_totals = []
        student_averages = []

        print("\n====== STUDENT-WISE ANALYSIS ======")

        for i in range(students_count):
            total = sum(marks_matrix[i])
            average = total / subjects_count

            student_totals.append(total)
            student_averages.append(average)

            print("\nStudent:", student_names[i])
            print("Total Marks:", total)
            print("Average Marks:", round(average, 2))

        # Identify top performers
        highest_total = max(student_totals)

        print("\n========== TOP PERFORMER ==========")

        for i in range(students_count):
            if student_totals[i] == highest_total:
                print(student_names[i],
                      "- Total Marks:", highest_total)

        # Calculate subject-wise statistics
        subject_totals = []
        subject_averages = []

        print("\n====== SUBJECT-WISE ANALYSIS ======")

        for j in range(subjects_count):
            total = 0

            for i in range(students_count):
                total = total + marks_matrix[i][j]

            average = total / students_count

            subject_totals.append(total)
            subject_averages.append(average)

            print("\nSubject:", subject_names[j])
            print("Total Marks:", total)
            print("Average Marks:", round(average, 2))

        # Find subjects with low average
        threshold = float(
            input("\nEnter low-average threshold: ")
        )

        print("\n====== LOW AVERAGE SUBJECTS ======")

        low_subject_found = False

        for j in range(subjects_count):
            if subject_averages[j] < threshold:
                print(
                    subject_names[j],
                    "- Average:",
                    round(subject_averages[j], 2)
                )
                low_subject_found = True

        if not low_subject_found:
            print("No subject has an average below the threshold.")

        print("\n====================================")
        print("       ANALYSIS COMPLETED")
        print("====================================")
