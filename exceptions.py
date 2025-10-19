class PhoneNumberException(Exception):
    def __init__(self, message):
        super().__init__(message) 

class ContactNotFound(Exception):
    def __init__(self, message="Contact not found."):
        super().__init__(message)

class ContactDataException(Exception):
    def __init__(self, message):
        super().__init__(message)   