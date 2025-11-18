#!/usr/bin/env python
# -*- coding: utf-8 -*#
# MVC Phone Directory with File Storage

import sys

# =========================
# Model (File-Based)
# =========================
class model_file:
    """ Data Model class storing data in a file """

    def __init__(self):
        self.directory = []
        try:
            myfile = open("directory.txt", "r")
        except:
            print("Can't open DataFile")
            sys.exit()

        lines = myfile.readlines()
        for line in lines:
            line = line.strip('\n')
            fields = line.split('\t')
            person = {}
            person["familyname"] = fields[0]
            person["firstname"] = fields[1]
            person["tel"] = fields[2]
            self.directory.append(person)
        myfile.close()

    def __del__(self):
        """ Destructor: save data back to file at the end """
        try:
            myfile = open("directory.txt", "w")
        except:
            print("Can't open DataFile")
            sys.exit()

        for person in self.directory:
            line = "\t".join([person['familyname'],
                              person['firstname'],
                              person['tel']])
            line += "\n"
            myfile.write(line)
        myfile.close()

    # Search for people by family name
    def search(self, name):
        persons = []
        for persn in self.directory:
            if persn["familyname"] == name:
                persons.append(persn)
        return persons

    # Get all people
    def get_all(self):
        return self.directory

    # Add a new person
    def add(self, name, firstname, tel):
        person = {}
        person["familyname"] = name
        person["firstname"] = firstname
        person["tel"] = tel
        self.directory.append(person)


# =========================
# View
# =========================
class view:
    def __init__(self):
        pass

    def input(self):
        """ Retrieve the name to search for """
        print("\nSearching for a phone")
        print("Give a family name:")
        name = input()
        return name

    def output(self, persons):
        """ Display information from a list of persons """
        print("\nList of people:")
        print(" %d found people " % len(persons))
        for pers in persons:
            print(pers["familyname"], pers["firstname"], pers['tel'])

    def input_add(self):
        """ Get details of a new person to add """
        print("\nAdd a person")
        print("Give a family name:")
        name = input()
        print("Give a first name:")
        firstname = input()
        print("Give a telephone number:")
        tel = input()
        return (name, firstname, tel)


# =========================
# Controller
# =========================
class controller:
    def __init__(self):
        """ Controller constructor """
        self.data_model = model_file()  # use file-based model
        self.myviewer = view()

    def run(self):
        """ Main menu loop """
        while True:
            print("\n=== Phone Directory Menu ===")
            print("1. Display all people")
            print("2. Search by family name")
            print("3. Add a new person")
            print("4. Add multiple people")
            print("5. Exit")
            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                all_persons = self.data_model.get_all()
                self.myviewer.output(all_persons)

            elif choice == "2":
                name = self.myviewer.input()
                persons = self.data_model.search(name)
                self.myviewer.output(persons)

            elif choice == "3":
                self.add_person()

            elif choice == "4":
                self.add_multiple()

            elif choice == "5":
                print("Exiting program. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 5.")

    def add_person(self):
        """ Add a new person """
        name, firstname, tel = self.myviewer.input_add()
        self.data_model.add(name, firstname, tel)
        print("\nPerson added successfully!")
        all_persons = self.data_model.get_all()
        self.myviewer.output(all_persons)

    def add_multiple(self):
        """ Add multiple people """
        while True:
            self.add_person()
            more = input("\nAdd another person? (y/n): ")
            if more.lower() != "y":
                break


# =========================
# Main Program
# =========================
if __name__ == '__main__':
    contro = controller()
    contro.run()
