"""Tarea 1: Sistema de validacion de descuento."""

# Datos de entrada del cliente.
nombre_cliente = input("Nombre del cliente: ")
edad = int(input("Edad: "))
monto_compra = float(input("Monto de la compra: "))
respuesta_membresia = input("Tiene membresia? (si/no): ").strip().lower()

# Esta expresion utiliza OR y acepta varias respuestas afirmativas.
tiene_membresia = (
    respuesta_membresia == "si"
    or respuesta_membresia == "sí"
    or respuesta_membresia == "s"
)

porcentaje_descuento = 0

# TODO 1: Si el monto es mayor o igual a 5000, agrega 10 al descuento.
if monto_compra >= 5000:
    porcentaje_descuento += 10

# TODO 2: Si el cliente tiene membresia, agrega 5 al descuento.
if tiene_membresia:
    porcentaje_descuento += 5

# TODO 3: Si la edad es 60 o mas, agrega 7 al descuento.
if edad >= 60:
    porcentaje_descuento += 7

# Los calculos finales ya estan preparados.
monto_descuento = monto_compra * porcentaje_descuento / 100
total_final = monto_compra - monto_descuento

# Resumen de la compra.
print(f"\nCliente: {nombre_cliente}")
print(f"Total antes del descuento: RD${monto_compra:,.2f}")
print(f"Porcentaje de descuento: {porcentaje_descuento}%")
print(f"Monto descontado: RD${monto_descuento:,.2f}")
print(f"Total despues del descuento: RD${total_final:,.2f}")

# TODO 4: Si porcentaje_descuento es igual a cero, muestra:
# "No aplica ningun descuento."
if porcentaje_descuento == 0:
    print("No aplica ningun descuento.")