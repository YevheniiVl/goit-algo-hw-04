def parse_input(user_input):
    """Розбирає введений рядок на команду та аргументи."""
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    """Додає новий контакт: add John 123456."""
    if len(args) != 2:
        return "Error: Provide name and phone (add John 123456)"
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    """Змінює номер: change John 098765."""
    if len(args) != 2:
        return "Error: Provide name and new phone (change John 098765)"
    name, new_phone = args
    if name not in contacts:
        return "Contact not found."
    contacts[name] = new_phone
    return "Contact updated."

def show_phone(args, contacts):
    """Показує номер: phone John."""
    if len(args) != 1:
        return "Error: Provide name (phone John)"
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    return contacts[name]

def show_all(args, contacts):
    """Показує всі контакти."""
    if not contacts:
        return "No contacts."
    lines = [f"{name}: {phone}" for name, phone in sorted(contacts.items())]
    return "\n".join(lines)

def main():
    contacts = {}  # Словник контактів
    print("Welcome to the assistant bot!\nКоманди: hello, add/change/phone [name] [phone], all, close/exit")
    
    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue
            
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(args, contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
