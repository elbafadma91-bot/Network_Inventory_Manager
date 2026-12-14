
from database import connect_db


def add_device(name, ip_address, device_type, location):
    """Ajouter un nouvel equipement."""

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO devices
            (name, ip_address, device_type, location)
            VALUES (?, ?, ?, ?)
        """, (name, ip_address, device_type, location))

        connection.commit()
        print("Equipement ajoute avec succes !")

    except Exception as error:
        print("Erreur :", error)

    finally:
        connection.close()


def show_devices():
    """Afficher tous les equipements."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM devices")
    devices = cursor.fetchall()

    if devices:
        print("\n===== LISTE DES EQUIPEMENTS =====")

        for device in devices:
            print("-----------------------------")
            print("ID :", device[0])
            print("Nom :", device[1])
            print("Adresse IP :", device[2])
            print("Type :", device[3])
            print("Localisation :", device[4])
    else:
        print("Aucun equipement trouve.")

    connection.close()


def search_device(ip_address):
    """Rechercher un equipement par adresse IP."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM devices WHERE ip_address = ?",
        (ip_address,)
    )

    device = cursor.fetchone()

    if device:
        print("Equipement trouve :", device)
    else:
        print("Equipement introuvable.")

    connection.close()


def delete_device(ip_address):
    """Supprimer un equipement par adresse IP."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM devices WHERE ip_address = ?",
        (ip_address,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Equipement supprime avec succes !")
    else:
        print("Equipement introuvable.")

    connection.close()
