#!/usr/bin/env python
# -*- coding: utf-8 -*#
# MVC Phone Directory with Add Feature

class model:
    """ Data model class """
    def __init__(self):
        self.directory = [
            {"firstname": 'Ahmed', "familyname": 'Mahdi', 'tel': '0778787887'},
            {"firstname": 'Mohamed', "familyname": 'Mahdi', 'tel': '0778787887'},
            {"firstname": 'Mounir', "familyname": 'Katibi', 'tel': '0778787887'},
            {"firstname": 'Noui', "familyname": 'Brahimi', 'tel': '0778787887'},
        ]

    def search(self, nom):
        """ Lookup for a tel by lastname """
        persons = []
        for persn in self.directory:
            if persn["familyname"] == nom:
                persons.append(persn)
        return persons

    def get_all(self):
        """ Return all people in the directory """
        persons = []
        for persn in self.directory:
            persons.append(persn)
        return persons

    def add(self, name, firstname, tel):
        """ Add a person """
        person = {}
        person["familyname"] = name
        person["firstname"] = firstname
        person["tel"] = tel
        self.directory.append(person)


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
        print("\nList of found people:")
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


class controller:
    def __init__(self):
        """ Controller constructor """
        self.data_model = model()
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


if __name__ == '__main__':
    contro = controller()
    contro.run()
