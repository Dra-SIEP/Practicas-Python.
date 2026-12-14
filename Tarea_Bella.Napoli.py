print("Bienvenida_a_Pizzeria_Bella_Napoli")

Menu = {"Pizza Margarita": {"Precio": 450, "Tipo":"Vegetariana"},
"Pizza Peperoni": {"Precio": 550, "Tipo":"No Vegetariana"},
"Pizza 4 Quesos": {"Precio": 600, "Tipo":"Vegetariana"},
"Pizza Pimientos": {"Precio": 500, "Tipo":"Vegetariana"},
"Pizza Napolitana": {"Precio": 650, "Tipo":"No Vegetariana"}}

Pedidos = [] 

while True:
    Cliente = input("Nombre del cliente: ")
    Tipo =input("Tipo de pizza (Vegetariana/No Vegetariana)").strip()
    for pizza, datos in Menu.items():
        if datos ["Tipo"].lower() == Tipo.lower():
            print(pizza, "- RD$", datos ["Precio"])

    pizza = input ("Qué pizza desea?").title()
    if not pizza.startswith("pizza"):
        pizza = "Pizza " + pizza

    if pizza in Menu and Menu[pizza]["Tipo"].lower() == Tipo.lower():
        cantidad = int(input("Cuántas pizzas desea?: "))
        subtotal = Menu[pizza] ["Precio"] * cantidad
        Pedidos.append({"cliente": Cliente, "pizza": pizza, "cantidad": cantidad, "subtotal": subtotal})

    else:
        print("Lo sentimos, ese producto no está disponible en este momento.")

    otro = input("Desea registrar otro pedido? (si/no): ").lower()
    if otro != "si":
        break

Total_ventas = 0
Total_pizzas = 0
Conteo_pizzas = {} 
Mayor_compra = 0 
Mejor_cliente = ""

for pedido in Pedidos:
    print(pedido["cliente"], "-", pedido["pizza"], "x", pedido["cantidad"], "= RD$", pedido["subtotal"])
    Total_ventas += pedido["subtotal"]
    Total_pizzas += pedido["cantidad"]

    if pedido["pizza"] in Conteo_pizzas:
        Conteo_pizzas[pedido["pizza"]] += pedido["cantidad"]

    else:
        Conteo_pizzas[pedido["pizza"]] = pedido["cantidad"]

    if pedido["subtotal"] > Mayor_compra:
        Mayor_compra = pedido["subtotal"] 
        Mejor_cliente = pedido["cliente"]
Pizza_mas_vendida = ""
max_cantidad = 0

for nombre_pizza, cantidad in Conteo_pizzas.items():
    if cantidad > max_cantidad:
        max_cantidad = cantidad
        Pizza_mas_vendida = nombre_pizza

print("Total de ventas: RD$", Total_ventas)
print("Cantidad total de pizzas:", Total_pizzas)       
print("Pizza mas vendida:", Pizza_mas_vendida, "con", max_cantidad) 
print("Cliente fiel:", Mejor_cliente, "con RD$", Mayor_compra)

      