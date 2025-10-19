from classes import AddressBook, Record
from decorators import input_error

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_contact(args, contacts: AddressBook):
    name, phone = args
    new_record = Record(name.capitalize())
    new_record.add_phone(phone)
    contacts.add_record(new_record)
    return "Contact added."

@input_error
def update_contact(args, contacts):
    name, old_phone, new_phone = args
    contacts.update_contact(name.capitalize(), old_phone, new_phone)
    return "Contact updated."

@input_error
def show_contact_number(args, contacts):
    name = args[0]
    return contacts.find(name.capitalize())

@input_error
def remove_phone_from_contact(args, contacts):
    name, phone = args
    contact_to_update = contacts.find(name.capitalize())
    contacts.remove_number_from_contact(contact_to_update, phone)
    return contacts.find(name.capitalize())

@input_error
def delete_contact(args, contacts: AddressBook):
    name = args[0]
    contacts.delete(name.capitalize())
    return "Contact deleted."

def show_all_contacts(contacts: AddressBook):
        return contacts.show_all()
