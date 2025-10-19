import re
from collections import UserDict
from exceptions import PhoneNumberException, ContactNotFound, ContactDataException

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)

class Name(Field):
    def __init__(self, value):
        super().__init__(value)

class Phone(Field):
    def __init__(self, value):
        self.value = self.validate_phone_number(value)
        super().__init__(self.value)

    def validate_phone_number(self, phone_number: str) -> str:
        # Remove all non-numeric characterse
        pattern = r"\d+"
        matches = re.findall(pattern, phone_number)
        cleaned_number = ''.join(matches)
    
        if len(cleaned_number) != 10:
            raise ValueError("Invalid phone number length.")
        
        cleaned_number = '+38' + cleaned_number
        return cleaned_number 
    
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def __str__(self) -> str:
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
    
    def add_phone(self, phone: str | Phone) -> None:
        new_phone = phone if type(phone) == Phone else Phone(phone)
        if self.check_is_phone_in_record(new_phone):
            raise PhoneNumberException("Phone number already exists for this contact.")

        self.phones.append(new_phone)
    
    def find_phone(self, phone: str) -> Phone:
        phone_to_check = Phone(phone)
        for stored_phone_record in self.phones:
            if stored_phone_record.value == phone_to_check.value:
                return stored_phone_record

        raise PhoneNumberException("Phone number not found in record.")
    
    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        new_phone_validated = Phone(new_phone)
        phone_record_to_edit = self.find_phone(old_phone)
        phone_record_to_edit.value = new_phone_validated.value

    def remove_phone(self, phone: str) -> None:
        phone_to_remove = Phone(phone)
        if not self.check_is_phone_in_record(phone_to_remove):
            raise PhoneNumberException("Indicated phone number does not exists for this contact.")
        
        if len(self.phones) <= 1:
            raise ContactDataException("Contacts should have at least 1 phone number.")

        self.phones = list(filter(lambda phone_record: phone_record.value != phone_to_remove.value, self.phones))  
        
    def check_is_phone_in_record(self, phone: Phone) -> bool:
        return any(stored_phone_record.value == phone.value for stored_phone_record in self.phones)
            

class AddressBook(UserDict):
    def __str__(self) -> str:
        constact_list = 'Your contacts:'
        for name, record in self.data.items():
            constact_list += f"\n{' '*2}{name}: {'; '.join(phone.value for phone in record.phones)}"
        return constact_list

    def add_record(self, record: Record) -> None:
        if self.check_is_in_contacts(record):
            current_record = self.find(record.name.value)
            for phone in record.phones:
                current_record.add_phone(phone)

        else:
           self.data[record.name.value] = record
    
    def find(self, name: str) -> Record:
        record_requested = self.data.get(name)
        if not record_requested:
            raise ContactNotFound()
        
        return record_requested
    
    def check_is_in_contacts(self, record: Record) -> bool:
        return record.name.value in self.data.keys()
    
    def show_all(self) -> None:
        print("No contacts added." if not self.data else self)

    def update_contact(self, record_name: str, old_phone: str, new_phone: str) -> None:
        record_to_update = self.find(record_name)
        record_to_update.edit_phone(old_phone, new_phone)    

    def remove_number_from_contact(self, contact: Record, phone: str) -> None:
        contact.remove_phone(phone)

    def delete(self, record_name: str) -> None:
        record_to_delete = self.find(record_name)
        del self.data[record_to_delete.name.value]
        
        
            
        

