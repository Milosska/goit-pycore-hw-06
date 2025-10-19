from handlers import parse_input, add_contact, update_contact, show_contact_number, show_all_contacts, remove_phone_from_contact, delete_contact
from classes import AddressBook

def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book)) 

        elif command == "change":
            print(update_contact(args, book))

        elif command == "phone":
            print(show_contact_number(args, book))  

        elif command == "all":
            show_all_contacts(book) 

        elif command == "remove":
            print(remove_phone_from_contact(args, book))

        elif command == "delete":
            print(delete_contact(args, book))      
        
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
