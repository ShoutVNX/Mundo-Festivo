
# CARRITO EVENTO ESPECIAL - MUNDO FESTIVO
# VERSION IMPERATIVA

from integracion_shopify import generar_enlace_shopify


# Catalogo de productos de la tienda

productos = [
    {"nombre": "Pack de globos", "precio": 2990, "stock": 20},
    {"nombre": "Guirnalda decorativa", "precio": 3490, "stock": 15},
    {"nombre": "Set de platos y vasos", "precio": 4990, "stock": 15},
    {"nombre": "Velas para cumpleaños", "precio": 1490, "stock": 30},
    {"nombre": "Kit de decoracion", "precio": 12990, "stock": 10}
]


# Mostrar los productos disponibles

print("===== MUNDO FESTIVO =====")
print("CATALOGO DE PRODUCTOS")
print()

for producto in productos:
    print("Producto:", producto["nombre"])
    print("Precio: $", producto["precio"])
    print("Stock disponible:", producto["stock"])
    print("-------------------------")


# Solicitar cantidad de invitados

invitados = 0

while invitados <= 0:
    try:
        invitados = int(input("Ingrese la cantidad de invitados: "))

        if invitados <= 0:
            print("La cantidad debe ser mayor que cero.")

    except ValueError:
        print("Debe ingresar un numero entero.")


# Mostrar cantidad de invitados

print("Cantidad de invitados:", invitados)


# Calcular cantidades recomendadas

cantidades = [
    1,
    1,
    (invitados + 9) // 10,
    1,
    (invitados + 19) // 20
]

print("\n===== CANTIDADES RECOMENDADAS =====")

for i in range(len(productos)):
    print(productos[i]["nombre"], ":", cantidades[i])


# Controlar disponibilidad de productos

print("\n===== REVISION DE STOCK =====")

for i in range(len(productos)):
    if cantidades[i] > productos[i]["stock"]:
        faltantes = cantidades[i] - productos[i]["stock"]
        print("Stock insuficiente:", productos[i]["nombre"])
        print("Unidades faltantes:", faltantes)
        cantidades[i] = productos[i]["stock"]
    else:
        print("Stock disponible:", productos[i]["nombre"])

print("\nCantidades finales:")

for i in range(len(productos)):
    print(productos[i]["nombre"], ":", cantidades[i])


# Seleccionar modalidad del carrito

print("\n===== MODO DE FUNCIONAMIENTO =====")
print("1. Modo automatico")
print("2. Modo interactivo")

opcion = input("Seleccione una opcion: ")

if opcion == "1":
    print("\nSe utilizara el modo automatico.")

elif opcion == "2":
    print("\nSe utilizara el modo interactivo.")
    print("Presione Enter para mantener la cantidad recomendada.")

    for i in range(len(productos)):
        print("\nProducto:", productos[i]["nombre"])
        print("Cantidad recomendada:", cantidades[i])
        print("Stock disponible:", productos[i]["stock"])

        nueva_cantidad = input("Ingrese nueva cantidad: ")

        if nueva_cantidad != "":
            try:
                nueva_cantidad = int(nueva_cantidad)

                if 0 <= nueva_cantidad <= productos[i]["stock"]:
                    cantidades[i] = nueva_cantidad
                else:
                    print("Cantidad no valida. Se mantiene la anterior.")

            except ValueError:
                print("Debe ingresar un numero entero. Se mantiene la cantidad anterior.")

else:
    print("Opcion no valida. Se utilizara el modo automatico.")


# Solicitar codigo de descuento

codigo = input("\nIngrese codigo de descuento (si tiene): ")


# Calcular subtotal

subtotal = 0

print("\n===== RESUMEN DEL CARRITO =====")

for i in range(len(productos)):
    cantidad = cantidades[i]
    precio = productos[i]["precio"]
    total_producto = cantidad * precio

    subtotal = subtotal + total_producto

    print("\nProducto:", productos[i]["nombre"])
    print("Cantidad:", cantidad)
    print("Precio unitario: $", precio)
    print("Total: $", total_producto)


# Calcular descuento

descuento = 0

if codigo.upper() == "FIESTA10":
    indice_kit = 4
    descuento = cantidades[indice_kit] * productos[indice_kit]["precio"] * 0.10
    print("\nCodigo FIESTA10 aplicado correctamente.")
else:
    if codigo != "":
        print("\nCodigo de descuento no valido.")


# Calcular total final

total = subtotal - descuento

print("\n========== RESUMEN FINAL ==========")
print("Subtotal: $", subtotal)
print("Descuento: $", int(descuento))
print("TOTAL FINAL: $", int(total))
print("===================================")


# Generar enlace para continuar la compra en Shopify

enlace = generar_enlace_shopify(cantidades, codigo)

if enlace is not None:
    print("\n===== CONTINUAR COMPRA EN SHOPIFY =====")
    print("Enlace:", enlace)
else:
    print("\nEl carrito esta vacio.")
