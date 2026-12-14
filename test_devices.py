from database import create_table
from devices import add_device, show_devices, search_device, delete_device

create_table()

add_device(
    "Router-01",
    "192.168.1.1",
    "Routeur",
    "Salle serveur"
)

show_devices()

search_device("192.168.1.1")