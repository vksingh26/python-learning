# Function
# Set
# Raising custom error and exception handling
# Logic building
#
# Contact Management System

contacts = {}
def show_menu():
    print("<<<< Contact Management System >>>>")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

def add_contact():
    name = input("Enter the contact name: ").strip().lower()
    phone = input("Enter the phone number: ").strip()

    if name in contacts:
        print('Contact already exists, skipping...')
    else:
        contacts[name] = phone
        print("Contact added successfully ✅")

def view_contact():
    if not contacts:
        print('No contacts exists')
    else:
        print(f"\nHere is all your contact:")
        for name, phone in contacts.items():
            print(f"You have contact {name} with phone {phone}")

def search_contact():
    search_name = input("Enter the contact name to search: ").strip().lower()
    info = contacts.get(search_name)
    if info:
        print(f"Successfully found your contact with {search_name}: {info}")
    else:
        print(f"No contact found for {search_name} 😔")

def delete_contact():
    search_name = input("Enter the contact name which you want to delete: ").strip().lower()
    info = contacts.get(search_name)
    if not info:
        print(f"Contact name not found {search_name}")
    else:
        del contacts[search_name]
        print(f"Deleted contact successfully with {search_name}")

    # try:
    #     del contacts[search_name]
    #     print(f"Deleted contact successfully with {search_name}")
    # except KeyError:
    #     print(f"Contact name not found {search_name}")


while True:
    show_menu()
    choice = input('Input a value between 1-5: ')
    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contact()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print('Good bye 👋')
        break
    else:
        print(f'Invalid choice {choice}, please try again')
