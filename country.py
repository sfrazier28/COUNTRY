#Simone Frazier CIS261 Country
def display_menu():
    print("The Country List Program")
    print()
    print("COMMAND MENU")
    print("view - View a country")
    print("add  - Add a country")
    print("del  - Delete a country")
    print("exit - Exit program")
    print()

def create_country_dictionary():
    return {
        "US": "United States",
        "JA": "Jamaica",
        "SW": "Sweden"
    }

def view_country(countries):
    for code in sorted(countries):
        print(code)

    code = input("\nEnter country code: ").upper()

    if code in countries:
        print("Country name:", countries[code])
    else:
        print("Invalid country code.")

def add_country(countries):
    code = input("Enter country code: ").upper()

    if code in countries:
        print("Country code already exists.")
    else:
        name = input("Enter country name: ")
        countries[code] = name
        print(f"{name} was added.")

def delete_country(countries):
    code = input("Enter country code: ").upper()

    if code in countries:
        removed = countries.pop(code)
        print(f"{removed} was deleted.")
    else:
        print("Invalid country code.")

def main():
    countries = create_country_dictionary()
    display_menu()

    while True:
        command = input("Command: ").lower()

        if command == "view":
            view_country(countries)
        elif command == "add":
            add_country(countries)
        elif command == "del":
            delete_country(countries)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.")

if __name__ == "__main__":
    main()
