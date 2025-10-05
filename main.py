from functions import Student


def menu():
    system=Student()
    while True:
        print("\n------Student MAnagement SYstem--------")
        print("!.Add Student")
        print("2.View Students")
        print("3.search Student")
        print("4.Update Student")
        print("5.Delete Student")
        print("6.Exit")
        
        
        
        option=input("Enter your choice from above:---")
        
        if option == "1":
            system.add_student()
        elif option =="2":
            system.view_students()
        elif option == "3":
            system.search_student()
        elif option == "4":
            system.update_student()
        elif option == "5":
            system.delete_student()
        elif option == "6":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    menu()