
# Student Timetable Conflict Detection

from datetime import datetime

print("===== STUDENT TIMETABLE CONFLICT DETECTION =====")

courses = []

n = int(input("Enter number of courses: "))

if n <= 0:

    print("Invalid number of courses")

else:

    valid = True

    for i in range(n):

        print("\n===== COURSE", i + 1, "=====")

        name = input("Enter course name: ")
        day = input("Enter day: ").strip().title()
        start = input("Enter start time (HH:MM): ")
        end = input("Enter end time (HH:MM): ")
        room = input("Enter room number: ").strip()

        try:
            start_time = datetime.strptime(start, "%H:%M")
            end_time = datetime.strptime(end, "%H:%M")

            if end_time <= start_time:
                print("Invalid time period")
                valid = False
                break

            if day not in [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"
            ]:
                print("Invalid day")
                valid = False
                break

            # Store schedule using a tuple
            schedule = (
                name,
                day,
                start_time,
                end_time,
                room
            )

            courses.append(schedule)

        except ValueError:
            print("Invalid time format. Use HH:MM")
            valid = False
            break

    if valid:

        student_conflicts = []
        room_conflicts = []

        for i in range(len(courses)):

            for j in range(i + 1, len(courses)):

                course1 = courses[i]
                course2 = courses[j]

                name1, day1, start1, end1, room1 = course1
                name2, day2, start2, end2, room2 = course2

                # Check overlapping time periods
                overlap = (
                    day1 == day2 and
                    max(start1, start2) < min(end1, end2)
                )

                if overlap:

                    student_conflicts.append(
                        (name1, name2, day1)
                    )

                    if room1 == room2:

                        room_conflicts.append(
                            (name1, name2, room1, day1)
                        )

        print("\n===== PROPOSED TIMETABLE =====")

        for course in courses:

            name, day, start, end, room = course

            print("\nCourse:", name)
            print("Day:", day)
            print("Time:", start.strftime("%H:%M"),
                  "to", end.strftime("%H:%M"))
            print("Room:", room)

        print("\n===== STUDENT SCHEDULE CONFLICTS =====")

        if student_conflicts:

            for conflict in student_conflicts:

                print(
                    conflict[0], "and", conflict[1],
                    "overlap on", conflict[2]
                )

        else:

            print("No student schedule conflicts")

        print("\n===== ROOM AVAILABILITY CONFLICTS =====")

        if room_conflicts:

            for conflict in room_conflicts:

                print(
                    conflict[0], "and", conflict[1],
                    "both use room", conflict[2],
                    "on", conflict[3]
                )

        else:

            print("No room availability conflicts")

        print("\n===== FINAL TIMETABLE STATUS =====")

        if not student_conflicts and not room_conflicts:

            print("Timetable is VALID")

        else:

            print("Timetable has CONFLICTS")

        print("Total Courses:", len(courses))
        print("Student Conflicts:", len(student_conflicts))
        print("Room Conflicts:", len(room_conflicts))
