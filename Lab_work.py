import os
doc_path = os.path.join(os.path.expanduser("~"), "Documents")

def main_menu():
    while True:
        print("\n==== Main Menu ====")
        print("1. Register Student")
        print("2. Open Student Record")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_student()
        elif choice == "2":
            open_student_record()
        elif choice == "3":
            print("Exiting the program.")
            break

def register_student():
    student_no = input("Enter Student number: ")
    l_name = input("Enter Last name: ").strip()
    f_name = input("Enter First name: ").strip()
    m_initial = input("Enter Middle Initial: ").strip()
    program = input("Enter program: ").strip()
    age = input("Enter Age: ").strip()
    gender = input("Enter Gender: ").strip()
    bday = input("Enter Birthdate (MM/DD/YYYY): ").strip()
    contact_no = input("Enter Contact number: ").strip()

    student_data = [
        f"Student Number: {student_no}",
        f"Last Name: {l_name}",
        f"First Name: {f_name}",
        f"Middle Initial: {m_initial}",
        f"Program: {program}",
        f"Age: {age}",
        f"Gender: {gender}",
        f"Birthdate: {bday}",
        f"Contact Number: {contact_no}"
    ]

    filename = f'{student_no}.txt'
    file_path = os.path.join(doc_path, filename)

    with open(file_path, 'w') as f_path:
        for line in student_data:
            f_path.write(line + '\n')

    print(file_path)
    print("\nFile added Succesfully!")
            
def open_student_record():
    look_stud = input("Enter Student number: ").strip()
    file_path = os.path.join(doc_path, look_stud + ".txt")
    try:
        with open(file_path, 'r') as f:
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print("Student record not found.")

if __name__ == "__main__":
    main_menu()