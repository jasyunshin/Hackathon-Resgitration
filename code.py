#Jason Shin
#AM
#Hackathon Registration

#workshop choices stay the same, so they go in a tuple.
workshops = ("Game Design", "AI Chatbots", "Robotics")

#everystudent's name is a key, and their workshop is its value.
registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()


def show_workshops(workshop_list):
    number = 1

    for workshop in workshop_list:
        print(str(number) + ". " + workshop)
        number = number + 1


def get_student_name():
    #lower and strip cleans the input so "  MAYA  " matches the dictionary key "maya".
    name = input("Enter student name: ").strip().lower()

    while name == "":
        print("Please enter a student name.")
        name = input("Enter student name: ").strip().lower()

    return name


def select_workshop(workshop_list):
    show_workshops(workshop_list)

    while True:
        choice = input("Enter workshop number: ").strip()

        #menu numbers start at 1, and tuple indexes start at 0.
        for index in range(len(workshop_list)):
            if choice == str(index + 1):
                return workshop_list[index]

        print("Please enter a valid workshop number. (올바른 워크숍 번호를 입력해 주세요.)")


def look_up_registration(registrations):
    name = get_student_name()

    if name in registrations:
        print("Workshop:", registrations[name])
    else:
        print("Student not found. (학생을 찾을 수 없습니다.)")


def check_in_student(registrations, checked_in):
    name = get_student_name()

    #check registration first, then see if the student already checked in.
    if name not in registrations:
        print("Student not found. (학생을 찾을 수 없습니다.)")
    elif name in checked_in:
        print("This student is already checked in. (이미 체크인되었습니다.)")
    else:
        checked_in.add(name)
        print(name.title(), "is checked in. (체크인 완료)")


def show_attendance_report(registrations, checked_in, workshop_list):
    #set difference finds the registered students who still need to check in.
    waiting = set(registrations) - checked_in

    print("\n========== ATTENDANCE REPORT ==========")
    print("Registered students:", len(registrations))
    print("Checked in:", len(checked_in))
    print("Still waiting for:", len(waiting))

    if len(waiting) == 0:
        print("Everyone is checked in!")
    else:
        for name in sorted(waiting):
            print("-", name.title())

    show_workshop_summary(registrations, checked_in, workshop_list)


def show_workshop_summary(registrations, checked_in, workshop_list):
    counts = {}

    #start every workshop at zero so all three appear in the summary.
    for workshop in workshop_list:
        counts[workshop] = {"registered": 0, "checked_in": 0}

    for name in registrations:
        workshop = registrations[name]
        counts[workshop]["registered"] += 1

        if name in checked_in:
            counts[workshop]["checked_in"] += 1

    print("\n========== ATTENDANCE BY WORKSHOP ==========")

    for workshop in workshop_list:
        registered_count = counts[workshop]["registered"]
        checked_in_count = counts[workshop]["checked_in"]
        print(workshop, "—", registered_count, "registered,", checked_in_count, "checked in")


def remove_check_in(checked_in):
    #.pop() needs at least one name in the set and returns the name it removes.
    if len(checked_in) == 0:
        print("There are no check-ins to remove.")
    else:
        name = checked_in.pop()
        print("Removed check-in for", name.title() + ".")


def clear_check_ins(checked_in):
    answer = input("Clear all check-ins? (yes/no): ").strip().lower()

    while answer != "yes" and answer != "no":
        print("Please enter yes or no.")
        answer = input("Clear all check-ins? (yes/no): ").strip().lower()

    if answer == "yes":
        checked_in.clear()
        print("All check-ins were cleared.")
    else:
        print("Reset canceled. (초기화 취소))")


def register_student(registrations, workshop_list):
    name = get_student_name()

    if name in registrations:
        print("This student is already registered.")
    else:
        workshop = select_workshop(workshop_list)
        registrations[name] = workshop
        print(name.title(), "is registered for", workshop + ".")


def change_workshop(registrations, workshop_list):
    name = get_student_name()

    if name in registrations:
        print("Current workshop:", registrations[name])
        workshop = select_workshop(workshop_list)

        # Assign a new workshop to the student's existing dictionary key.
        registrations[name] = workshop
        print(name.title(), "is now registered for", workshop + ".")
    else:
        print("Student not found.")


def show_workshop_check_ins(registrations, checked_in, workshop_list):
    workshop = select_workshop(workshop_list)
    workshop_students = set()

    for name in registrations:
        if registrations[name] == workshop:
            workshop_students.add(name)

    #intersection finds students who are in this workshop and checked in.
    workshop_check_ins = workshop_students & checked_in

    print("\n==========", workshop.upper(), "CHECK-INS ==========")
    print("Checked in:", len(workshop_check_ins))

    if len(workshop_check_ins) == 0:
        print("Nobody has checked in for this workshop yet.")
    else:
        for name in sorted(workshop_check_ins):
            print("-", name.title())


#showing the menu until the volunteer chooses 10.
choice = ""

while choice != "10":
    print("\n========== Hackathon Registration Menu ==========")
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        show_workshops(workshops)
    elif choice == "2":
        look_up_registration(registrations)
    elif choice == "3":
        check_in_student(registrations, checked_in)
    elif choice == "4":
        show_attendance_report(registrations, checked_in, workshops)
    elif choice == "5":
        remove_check_in(checked_in)
    elif choice == "6":
        clear_check_ins(checked_in)
    elif choice == "7":
        register_student(registrations, workshops)
    elif choice == "8":
        change_workshop(registrations, workshops)
    elif choice == "9":
        show_workshop_check_ins(registrations, checked_in, workshops)
    elif choice != "10":
        print("Please select an option from 1 to 10.")

print("안녕히 가세요")

# 1. A tuple is appropriate since the workshops are fixed. A list would be
#    more appropriate if workshops could be added or removed by a volunteer.
# 2. A student is registered by adding their name as a key and an assigned
#    workshop as the value. A student being moved changes the value for that
#    existing key.
# 3. option 4 checks for students that still need to check in by using set
#    difference. option 9 checks for students that are checked in for one
#    workshop using set intersection.
# 4. Using .pop() removes and returns a name from the set. We first check for
#    the existence of the set because if the set is empty then a call to
#    .pop() would cause an exception to be raised.
# 5. Using .clear() empties the check in set. All registered students will
#    still have their assigned workshop and be listed under Still waiting for.