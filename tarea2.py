"""Tarea 2: Evaluador de presupuesto personal."""

print("Evaluador de Presupuesto Personal")

# Datos de entrada del usuario.
nombre_usuario = input("Nombre del usuario: ")
ingreso_mensual = float(input("Ingreso mensual: "))
gastos_mensuales = float(input("Total de gastos mensuales: "))
ahorro_deseado = float(input("Monto que desea ahorrar: "))

# Calculo principal del presupuesto.
balance = ingreso_mensual - gastos_mensuales - ahorro_deseado

# El resumen ya esta preparado.
print(f"\nHola, {nombre_usuario}.")
print(f"Ingreso mensual: RD${ingreso_mensual:,.2f}")
print(f"Gastos mensuales: RD${gastos_mensuales:,.2f}")
print(f"Ahorro deseado: RD${ahorro_deseado:,.2f}")
print(f"Balance: RD${balance:,.2f}")

# TODO 1: Clasifica el presupuesto usando if, elif y else.
# balance > 0  -> Presupuesto saludable
# balance == 0 -> Presupuesto justo
# balance < 0  -> Presupuesto en deficit
if balance > 0:
    print("Presupuesto saludable.")
elif balance == 0:
    print("Presupuesto justo.")
else:
    print("Presupuesto en deficit.")

# TODO 2: Si los gastos son mayores que el ingreso, muestra una advertencia.
if gastos_mensuales > ingreso_mensual:
    print("Advertencia: Los gastos mensuales son mayores que el ingreso mensual.")

# TODO 3: Si el ahorro es mayor que el 30% del ingreso,
# muestra que el ahorro deseado es ambicioso.
if ahorro_deseado > ingreso_mensual * 0.30:
    print("El ahorro deseado es ambicioso.")