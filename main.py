
from database import create_table
from devices import add_device, show_devices, search_device, delete_device


def main():
    create_table()

    while True:
        print("\n===== NETWORK INVENTORY MANAGER =====")
        print("1. Ajouter un equipement")
        print("2. Afficher les equipements")
        print("3. Rechercher un equipement")
        print("4. Supprimer un equipement")
        print("5. Quitter")

        choice = input("\nChoisissez une option : ")

        if choice == "1":
            name = input("Nom : ")
            ip = input("Adresse IP : ")
            device_type = input("Type : ")
            location = input("Localisation : ")

            add_device(name, ip, device_type, location)

        elif choice == "2":
            show_devices()

        elif choice == "3":
            ip = input("Adresse IP a rechercher : ")
            search_device(ip)

        elif choice == "4":
            ip = input("Adresse IP a supprimer : ")
            delete_device(ip)

        elif choice == "5":
            print("Merci d'avoir utilise Network Inventory Manager !")
            break

        else:
            print("Option invalide. Reessayez.")


if __name__ == "__main__":
    main()
