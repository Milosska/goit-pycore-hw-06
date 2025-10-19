## Task 1

### Task description

Develop a system for managing an address book.

**Entities**:

- **Field**: Base class for record fields.
- **Name**: Class for storing a contact’s name. Required field.
- **Phone**: Class for storing a phone number. Must validate the format (10 digits).
- **Record**: Class for storing contact information, including the name and a list of phone numbers.
- **AddressBook**: Class for storing and managing records.

**Functionality**:

1. AddressBook:
   - Add records.
   - Search records by name.
   - Delete records by name.
2. Record:
   - Add phone numbers.
   - Delete phone numbers.
   - Edit phone numbers.
   - Search for a phone number.

**Evaluation Criteria**:

1. Class AddressBook:

   - The add_record method is implemented, which adds a record to self.data.
   - The find method is implemented, which finds a record by name.
   - The delete method is implemented, which deletes a record by name.

2. Class Record:

   - The Name object is stored in a separate attribute.
   - A list of Phone objects is stored in a separate attribute.
   - Methods are implemented for adding (add_phone), deleting (remove_phone), editing (edit_phone), and searching for Phone objects (find_phone).

3. Class Phone:
   - Phone number validation is implemented (it must check for 10 digits).

### Execution

1. Open the terminal and run the console bot script:

   ```bash
   python main.py
   ```

2. The program will wait for your commands. Use valid commands listed in the commnds section.
3. To run the tests mode enter to the terminal comand below. Consoles will correspond the comments.
   ```bash
   python tests.py
   ```

> **Note:** Code includes phone number normalization, so all the numbers will be updated to have '+38' prefixes

### Comands

The assistant supports the following commands:

- **`hello`** — greets the user with a friendly message.
- **`add [name] [phone number]`** — adds a new contact or phone number for existing contact to the contact list.
- **`change [name] [new phone number]`** — updates the phone number of an existing contact.
- **`phone [name]`** — displays the phone number of the specified contact.
- **`all`** — shows all saved contacts with their phone numbers.
- **`remove [name] [new phone number]`** — removes the phone number of an existing contact. If the contact has only one number, will throw an Exceprion.
- **`delete [name]`** — deletes the contact from the contact book.
- **`close`** or **`exit`** — ends the program with a farewell message.

Any command that does not match the formats above will be considered invalid.
Commands and contact names are case-insensitive.
