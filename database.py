
import sqlite3

DATABASE_NAME = "network_inventory.db"


def connect_db():
    """Créer une connexion avec la base de données."""
    connection = sqlite3.connect(DATABASE_NAME)
    return connection


def create_table():
    """Créer la table des équipements réseau."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            ip_address TEXT NOT NULL UNIQUE,
            device_type TEXT NOT NULL,
            location TEXT
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("Base de données créée avec succès !")
