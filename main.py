import pyscript  # type: ignore
from pyscript import document  # type: ignore


def show_glee(e):
    document.getElementById("glee_page").style.display = "block"
    document.getElementById("element_page").style.display = "none"
    document.getElementById("about_page").style.display = "none"


def show_elements(e):
    document.getElementById("glee_page").style.display = "none"
    document.getElementById("element_page").style.display = "block"
    document.getElementById("about_page").style.display = "none"


def show_about(e):
    document.getElementById("glee_page").style.display = "none"
    document.getElementById("element_page").style.display = "none"
    document.getElementById("about_page").style.display = "block"


def candidate_checker(e):
    club_members = ["yna sabulao", "max calata", "nathan bernaldez", "kate velo", "sophie gamban"]

    first = document.getElementById("first_name").value
    last = document.getElementById("last_name").value
    name = first + " " + last

    if name.lower().strip() in club_members:
        message = "Congratulations! " + name + ", you are now a part of the Glee Club!"
    else:
        message = "Sorry " + name + ", your name is not on the list."

    document.getElementById("result").innerText = message

non_metals = {
    "Hydrogen": ["H", 1, "1.008"],
    "Helium": ["He", 2, "4.003"],
    "Boron": ["B", 5, "10.811"],
    "Carbon": ["C", 6, "12.011"],
    "Nitrogen": ["N", 7, "14.007"],
    "Oxygen": ["O", 8, "16.00"],
    "Fluorine": ["F", 9, "18.998"],
    "Neon": ["Ne", 10, "20.1797"],
    "Silicon": ["Si", 14, "28.085"],
    "Phosphorus": ["P", 15, "30.974"],
    "Sulfur": ["S", 16, "32.06"],
    "Chlorine": ["Cl", 17, "35.45"],
    "Selenium": ["Se", 34, "78.971"],
    "Bromine": ["Br", 35, "79.904"],
    "Krypton": ["Kr", 36, "83.798"],
    "Tellurium": ["Te", 52, "127.60"],
    "Iodine": ["I", 53, "126.904"],
}


def find_element(e):
    name = document.getElementById("non_metal").value.strip().title()

    if name in non_metals:
        symbol = non_metals[name][0]
        number = non_metals[name][1]
        mass = non_metals[name][2]
        result = "Symbol: " + symbol + " | Atomic Number: " + str(number) + " | Atomic Mass: " + mass
    else:
        result = name + " is not in the non-metals list."

    document.getElementById("output").innerText = result