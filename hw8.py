contects=[]
def add_contects():
    name=print(input('entre name:'))
    Phonenumber=int(print(input("entre phone number:")))
    Emailaddress=print(input("entre email address and please put @gimal.com in it:"))
    contects=print (input("serch your contents"))

    contects[
        "name":name,
        "phone number":Phonenumber,
         "email":Emailaddress,
    ]
    contects.append(contects)


    print("contect added succsfully")
    def view_all_contacts():
        if not contects:
            print("📭 No contacts found.\n")
        return
        print("all contects")
        print("-"*30)
    
    print("-"*30)

    def search_names():
        search_name=print(input('search name:'))
        if input("serch name")==search_name:
            print(search_name)
        return
    def delete_name():
        deletename= input("enter name to delete:")
        if deletename in contects:
            contects.remove(deletename)
            print(f"Contact {deletename} deleted successfully.")
        else:
            print(f"Contact {deletename} not found.")


while True:
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_names()
    elif choice == "4":
        delete_contact()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")