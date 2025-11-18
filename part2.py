#!/usr/bin/env python
# -*- coding: utf-8 -*#
# MVC Phone Directory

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


class controller:
    def __init__(self):
        """ controller constructor """
        self.data_model = model()
        self.viewer = view()

    def run(self):
        """ Main menu loop """
        while True:
            print("\n=== Phone Directory Menu ===")
            print("1. Display all people")
            print("2. Search by family name")
            print("3. Exit")
            choice = input("Enter your choice (1-3): ")

            if choice == "1":
                # Display all people
                all_persons = self.data_model.get_all()
                self.viewer.output(all_persons)

            elif choice == "2":
                # Search by family name
                name = self.viewer.input()
                persons = self.data_model.search(name)
                self.viewer.output(persons)

            elif choice == "3":
                print("Exiting program. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == '__main__':
    contro = controller()
    contro.run()
