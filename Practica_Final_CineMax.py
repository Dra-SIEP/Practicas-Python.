print("Bienvenida_a_CineMax")

Cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],}

for dia in Cartelera:
    for funcion in Cartelera[dia]:
        funcion["asientos"] = [["L" for _ in range(6)] for _ in range(6)]

def pedir_dia():
    while True:
        dia = input ("Ingresa el dia (Lunes a Domingo): ").strip().capitalize()

        if dia == "Miercoles":
            dia = "Miércoles"
        elif dia == "Sabado":
            dia = "Sábado"

        if dia in Cartelera:
            return dia
        else:
            print("Dia no disponible. Elige entre Lunes a Domingo.")

def ver_cartelera():
    dia = pedir_dia()
    print("Cartelera del", dia)
    for funcion in Cartelera [dia]:
        print("Sala", funcion["sala"], funcion["horario"], funcion["formato"], funcion["pelicula"])

def buscar_funcion(dia, sala, horario):
    horario_limpio = horario.replace(" ", "").lower()
    for funcion in Cartelera[dia]:
        horario_cartelera = funcion["horario"].replace(" ", "").lower()
        if funcion["sala"] == sala and horario_cartelera == horario_limpio:
            return funcion
        return None

def imprimir_matriz(funcion):
    print(f"Pelicula: {funcion['pelicula']}, Formato: {funcion['formato']}")
    print("1 2 3 4 5 6")
    letras = ["A", "B", "C", "D", "E", "F"]
    for i in range(6):
        fila_texto = " ".join(funcion["asientos"][i])
        print(f"{letras[i]} {fila_texto}")

def mostrar_asientos():
 dia = pedir_dia()
 sala = int(input("Ingrese el numero de sala (1-5): "))
 horario = input("Ingrese el horario (Ej. 2:00pm): ").strip()
 funcion = buscar_funcion(dia, sala, horario)
 if not funcion:
     print("No se encontro ninguna funcion con estos datos.")
     return

 imprimir_matriz(funcion)

def reservar_asiento():
    dia = pedir_dia()
    sala = int(input("Ingrese el numero de sala 1-5 "))
    horario = input("Ingrese el horario (Ej. 2:00pm): ").strip()
    funcion = buscar_funcion(dia, sala, horario)
    if not funcion:
      print("No se encontro ninguna funcion con estos datos.")
      return

    imprimir_matriz(funcion)
    asiento = input("Ingrese el asiento a reservas (Ej. A1, B4): ").strip().upper()
    letras = ["A", "B", "C", "D", "E", "F"]
    if len(asiento) != 2 or asiento[0] not in letras or not asiento[1].isdigit():
      print("Formato invalido. Use una letra y un numero (A2).")
      return

    fila = letras.index(asiento[0])
    columna = int(asiento[1]) - 1

    if columna < 0 or columna > 6:
        print("Numero de columna fuera de rango (1-6).")
        return

    if funcion["asientos"][fila][columna] == "L":
        funcion["asientos"][fila][columna] = "X"
        print("Asiento", asiento, "reservado con exito.")
    else:
        print("El asiento", asiento, "ya esta reservado.")

def cancelar_reserva():
    dia = pedir_dia()
    sala = int(input("Ingrese el numero de sala (1-5): "))
    horario = input("Ingrese el horario (Ej. 2:00pm): ").strip()
    funcion = buscar_funcion(dia, sala, horario)
    if not funcion:
        print("No se encontro ninguna funcion.")
        return

    imprimir_matriz(funcion)
    asiento = input("Ingrese el asiento que quiere cancelar (Ej. A1): ").strip.upper()
    letras = ["A", "B", "C", "D", "E", "F"]

    if len(asiento) != 2 or asiento[0] not in letras or not asiento [1].isdigit():
        print("Formato invalido.")
        return

    fila = letras.index(asiento[0])
    columna = int(asiento[1]) - 1
    
    if columna < 0 or columna > 6:
        print("Numero de columna fuera de rango (1-6).")
        return
    
    if funcion["asientos"][fila][columna] == "X":
        funcion["asientos"][fila][columna] = "L"
        print("Reserva del asiento", asiento, "cancelado con exito.")
    else:
        print("El asiento", asiento, "no esta reservado.")

def ver_disponibilidad():
    dia = pedir_dia()
    print("Disponibilidad del", dia)

    for funcion in Cartelera[dia]:
        libres = 0
        ocupados = 0

        for fila in funcion["asientos"]:
            libres = libres + fila.count("L")
            ocupados = ocupados + fila.count("X")

        print("Sala", funcion["sala"], funcion["pelicula"], funcion["horario"], "-> Libres:", libres, "Ocupados:", ocupados)


while True:
    print("CineMax - Sistema de Reservas")
    print("1. Ver cartelera de un dia")
    print("2. Mostrar asientos de una funcion")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        ver_cartelera()
    elif opcion == "2":
        mostrar_asientos()
    elif opcion == "3":
        reservar_asiento()
    elif opcion == "4":
        cancelar_reserva()
    elif opcion == "5":
        ver_disponibilidad()
    elif opcion == "6":
        print("Gracias por usar CineMax!")
        break
    else:
        print("Opcion invalida.")
