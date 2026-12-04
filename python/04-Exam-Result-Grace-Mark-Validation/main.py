
# Examination Result and Grace-Mark Validation

print("===== EXAMINATION RESULT SYSTEM =====")

student_name = input("Enter student name: ")

n = int(input("Enter number of subjects: "))

if n <= 0:
    print("Invalid number of subjects")

else:
    subjects = []
    valid_input = True

    for i in range(n):

        print("\nSubject", i + 1)

        name = input("Enter subject name: ")
        maximum = int(input("Enter maximum marks: "))
        pass_mark = int(input("Enter pass marks: "))
        marks = int(input("Enter obtained marks: "))

        if maximum <= 0:
            print("Invalid maximum marks")
            valid_input = False
            break

        if pass_mark < 0 or pass_mark > maximum:
            print("Invalid pass marks")
            valid_input = False
            break

        if marks < 0 or marks > maximum:
            print("Invalid obtained marks")
            valid_input = False
            break

        subjects.append([name, maximum, pass_mark, marks])

    if valid_input:

        total_maximum = 0
        total_marks = 0
        grace_needed = 0

        for subject in subjects:

            name, maximum, pass_mark, marks = subject

            total_maximum += maximum
            total_marks += marks

            if marks < pass_mark:
                grace_needed += pass_mark - marks

        grace_limit = 5
        grace_awarded = 0

        if 0 < grace_needed <= grace_limit:

            for subject in subjects:

                name, maximum, pass_mark, marks = subject

                if marks < pass_mark:
                    required = pass_mark - marks

                    subject[3] = min(
                        marks + required,
                        maximum
                    )

                    grace_awarded += required

        final_total = 0
        failed_subjects = []

        print("\n===== FINAL SUBJECT RESULTS =====")

        for subject in subjects:

            name, maximum, pass_mark, marks = subject

            final_total += marks

            if marks >= pass_mark:
                status = "PASS"
            else:
                status = "FAIL"
                failed_subjects.append(name)

            print("\nSubject:", name)
            print("Maximum Marks:", maximum)
            print("Final Marks:", marks)
            print("Pass Marks:", pass_mark)
            print("Status:", status)

        percentage = (final_total / total_maximum) * 100

        print("\n===== FINAL RESULT =====")

        print("Student Name:", student_name)
        print("Total Maximum Marks:", total_maximum)
        print("Total Marks:", final_total)
        print("Grace Marks Awarded:", grace_awarded)
        print("Percentage:", round(percentage, 2), "%")

        if len(failed_subjects) == 0:

            print("Result: PASS")

            if percentage >= 75:
                classification = "DISTINCTION"

            elif percentage >= 60:
                classification = "FIRST CLASS"

            elif percentage >= 50:
                classification = "SECOND CLASS"

            else:
                classification = "PASS CLASS"

            print("Classification:", classification)

        else:

            print("Result: FAIL")
            print("Failed Subjects:", failed_subjects)
            print("Classification: NOT ELIGIBLE")
