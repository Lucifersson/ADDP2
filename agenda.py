import csv


def menu():
    print(f"Seleccione una de las siguientes opciones: "
          f"\n1. Guardar contacto."
          f"\n2. Modificar contacto."
          f"\n3. Eliminar contacto."
          f"\n4. Buscar contacto."
          f"\n5. Listar contactos."
          f"\n0. Salir.")


def create_file(file_name):
    with open(file_name + ".csv", 'w') as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(['Nombre', 'Apellidos', 'Correo', 'Teléfono', 'Teléfono 2', 'Dirección'])

    return file_name + ".csv"


def switch(option, file):
    match (option):
        case 1:
            save_contact(file)
        case 2:
            modify_contact(file)
        case 3:
            delete_contact(file)
        case 4:
            search_contact(file)
        case 5:
            list_contacts(file)


def save_contact(file, modify=False):
    if not modify:
        fields = [
            input("Ingrese el nombre del contacto: "),
            input("Ingrese los apellidos del contacto: "),
            input("Ingrese el correo del contacto: "),
            input("Ingrese el teléfono del contacto: "),
            input("Ingrese el teléfono 2 del contacto (opcional): "),
            input("Ingrese la dirección del contacto: ")
        ]
    else:
        fields = [
            input("Ingrese el nuevo nombre del contacto: "),
            input("Ingrese los nuevos apellidos del contacto: "),
            input("Ingrese el nuevo correo del contacto: "),
            input("Ingrese el nuevo teléfono del contacto: "),
            input("Ingrese el nuevo teléfono 2 del contacto (opcional): "),
            input("Ingrese la nueva dirección del contacto: ")
        ]

    with open(file, 'a') as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(fields)


def delete_contact(file, show_message=True):
    search_mail = input("Ingrese el correo del contacto a eliminar: ")

    with open(file, 'r') as f:
        if search_mail in f.read():
            dict_file = csv.DictReader(f, delimiter=';')
            rows = [row for row in dict_file if row['Correo'] != search_mail]
            fieldnames = dict_file.fieldnames

            with open(file, 'w') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=';')
                writer.writeheader()
                writer.writerows(rows)

            if show_message:
                print(f"Contacto con correo {search_mail} eliminado (si existía).")

            return True

        else:
            print("No existe el contacto.")
            return False


def search_contact(file):
    contact_data = input("Ingrese al menos un dato sobre el contacto a buscar: ")

    with open(file, 'r') as f:
        dict_file = csv.DictReader(f, delimiter=';')
        found = False
        for row in dict_file:
            if contact_data in row.values():
                print(row)
                found = True
        if not found:
            print("No se encontraron contactos con ese dato.")


def list_contacts(file):
    with open(file, 'r') as f:
        print(sorted([line.strip().replace(";", " ") for line in f]))


def modify_contact(file):
    if delete_contact(file, show_message=False):
        save_contact(file, modify=True)
        print("Contacto modificado.")
    else:
        print("No se pudo modificar el contacto porque no existe.")
        #nota para hacer push, quitar


def main():
    file_name = "contactos"
    created_file = create_file(file_name)

    option = 1
    while option != 0:
        option = int(input(menu()))
        switch(option, created_file)


if __name__ == '__main__':
    main()
