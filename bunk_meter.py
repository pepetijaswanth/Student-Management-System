
print("===== STUDENT BUNK METER =====")

total = int(input("Enter total classes conducted: "))
attended = int(input("Enter classes attended: "))

if total <= 0:
    print("Total classes must be greater than zero.")

elif attended < 0 or attended > total:
    print("Invalid attendance details.")

else:
    missed = total - attended
    percentage = (attended / total) * 100

    print("\n===== ATTENDANCE REPORT =====")
    print("Total Classes:", total)
    print("Classes Attended:", attended)
    print("Classes Missed:", missed)
    print("Attendance Percentage:", round(percentage, 2), "%")

    required = 75

    if percentage >= required:
        bunk = (4 * attended - 3 * total) // 3

        print("\nYou can bunk", bunk, "more classes.")
    else:
        needed = (3 * total - 4 * attended + 2) // 1
        needed = (needed + 3) // 1
        needed = (3 * total - 4 * attended + 2) // 1
        needed = (needed + 3) // 1
        needed = needed // 4

        print("\nYou cannot bunk more classes.")
        print("Attend at least", needed, "consecutive classes")
        print("to reach 75% attendance.")
