import json
import os

FILE_NAME = "contacts.json"


# Load contacts
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save contacts
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add Contact
def add_contact(contacts):
    print("\n----- Add Contact -----")

    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Address": address
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("\nContact Added Successfully.")


# View Contacts
def view_contacts(contacts):

    print("\n========== CONTACT LIST ==========")

    if not contacts:
        print("No Contacts Available.")
        return

    print("{:<20}{:<15}".format("Name", "Phone"))
    print("-" * 35)

    for contact in contacts:
        print("{:<20}{:<15}".format(contact["Name"], contact["Phone"]))


# Search Contact
def search_contact(contacts):

    search = input("\nEnter Name or Phone: ").lower()

    found = False

    for contact in contacts:

        if search == contact["Name"].lower() or search == contact["Phone"]:

            print("\nContact Found")
            print("---------------------------")
            print("Name    :", contact["Name"])
            print("Phone   :", contact["Phone"])
            print("Email   :", contact["Email"])
            print("Address :", contact["Address"])
            found = True

    if not found:
        print("Contact Not Found.")


# Update Contact
def update_contact(contacts):

    phone = input("\nEnter Phone Number of Contact to Update: ")

    for contact in contacts:

        if contact["Phone"] == phone:

            print("\nLeave Blank to Keep Old Value")

            new_name = input(f"Name ({contact['Name']}): ")
            new_phone = input(f"Phone ({contact['Phone']}): ")
            new_email = input(f"Email ({contact['Email']}): ")
            new_address = input(f"Address ({contact['Address']}): ")

            if new_name:
                contact["Name"] = new_name

            if new_phone:
                contact["Phone"] = new_phone

            if new_email:
                contact["Email"] = new_email

            if new_address:
                contact["Address"] = new_address

            save_contacts(contacts)

            print("\nContact Updated Successfully.")
            return

    print("Contact Not Found.")


# Delete Contact
def delete_contact(contacts):

    phone = input("\nEnter Phone Number to Delete: ")

    for contact in contacts:

        if contact["Phone"] == phone:

            contacts.remove(contact)
            save_contacts(contacts)

            print("Contact Deleted Successfully.")
            return

    print("Contact Not Found.")


# Main Program
def main():

    contacts = load_contacts()

    while True:

        print("\n")
        print("=" * 40)
        print("      CONTACT BOOK SYSTEM")
        print("=" * 40)

        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("\nThank You for Using Contact Book.")
            break

        else:
            print("Invalid Choice.")


main()