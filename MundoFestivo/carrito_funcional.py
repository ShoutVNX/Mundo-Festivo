
# CARRITO EVENTO ESPECIAL - MUNDO FESTIVO
# VERSION FUNCIONAL

from functools import reduce
from integracion_shopify import generar_enlace_shopify


# Catalogo de productos
# Cada producto se representa mediante una tupla:
# (nombre, precio, stock)

productos = (
    ("Pack de globos", 2990, 20),
    ("Guirnalda decorativa", 3490, 15),
    ("Set de platos y vasos", 4990, 15),
    ("Velas para cumpleaños", 1490, 30),
    ("Kit de decoracion", 12990, 10)
)


# Funcion pura para mostrar un producto

def mostrar_producto(producto):
    nombre, precio, stock = producto
    print("Producto:", nombre)
    print("Precio: $", precio)
    print("Stock disponible:", stock)


# Funcion pura para calcular las cantidades recomendadas

def calcular_cantidades(invitados):
    return (
        1,
        1,
        (invitados + 9) // 10,
        1,
        (invitados + 19) // 20
    )


# Funcion pura para ajustar las cantidades al stock

def revisar_stock(productos, cantidades):
    return tuple(
        min(cantidad, producto[2])
        for producto, cantidad in zip(productos, cantidades)
    )


# Funcion pura para calcular el total de un producto

def calcular_total_producto(datos):
    producto, cantidad = datos
    return producto[1] * cantidad


# Funcion pura para calcular el subtotal

def calcular_subtotal(productos, cantidades):
    datos = tuple(zip(productos, cantidades))
    totales = tuple(map(calcular_total_producto, datos))

    return reduce(lambda acumulado, total: acumulado + total, totales, 0)


# Funcion pura para calcular el descuento

def calcular_descuento(productos, cantidades, codigo):
    if codigo.upper() == "FIESTA10":
        return productos[4][1] * cantidades[4] * 0.10

    return 0


# Mostrar catalogo

print("===== MUNDO FESTIVO =====")
print("CATALOGO DE PRODUCTOS")
print()

for producto in productos:
    mostrar_producto(producto)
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


# Calcular cantidades recomendadas

cantidades = calcular_cantidades(invitados)

print("\nCantidad de invitados:", invitados)
print("\n===== CANTIDADES RECOMENDADAS =====")

for producto, cantidad in zip(productos, cantidades):
    print(producto[0], ":", cantidad)


# Revisar disponibilidad de stock

print("\n===== REVISION DE STOCK =====")

cantidades = revisar_stock(productos, cantidades)

for producto, cantidad_recomendada, cantidad_final in zip(
    productos, calcular_cantidades(invitados), cantidades
):
    if cantidad_final < cantidad_recomendada:
        print("Stock insuficiente:", producto[0])
        print("Unidades faltantes:", cantidad_recomendada - cantidad_final)
    else:
        print("Stock disponible:", producto[0])

print("\nCantidades finales:")

for producto, cantidad in zip(productos, cantidades):
    print(producto[0], ":", cantidad)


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

    nuevas_cantidades = []

    for producto, cantidad in zip(productos, cantidades):
        print("\nProducto:", producto[0])
        print("Cantidad recomendada:", cantidad)
        print("Stock disponible:", producto[2])

        nueva_cantidad = input("Ingrese nueva cantidad: ")

        if nueva_cantidad == "":
            nuevas_cantidades.append(cantidad)
        else:
            try:
                valor = int(nueva_cantidad)

                if 0 <= valor <= producto[2]:
                    nuevas_cantidades.append(valor)
                else:
                    print("Cantidad no valida. Se mantiene la anterior.")
                    nuevas_cantidades.append(cantidad)

            except ValueError:
                print("Debe ingresar un numero entero. Se mantiene la cantidad anterior.")

    cantidades = tuple(nuevas_cantidades)

else:
    print("Opcion no valida. Se utilizara el modo automatico.")


# Solicitar codigo de descuento

codigo = input("\nIngrese codigo de descuento (si tiene): ")


# Filtrar productos con cantidades mayores a cero

productos_en_carrito = tuple(
    filter(
        lambda datos: datos[1] > 0,
        zip(productos, cantidades)
    )
)


# Calcular subtotal y descuento

subtotal = calcular_subtotal(productos, cantidades)
descuento = calcular_descuento(productos, cantidades, codigo)
total = subtotal - descuento


# Mostrar resumen del carrito

print("\n===== RESUMEN DEL CARRITO =====")

for producto, cantidad in productos_en_carrito:
    print("\nProducto:", producto[0])
    print("Cantidad:", cantidad)
    print("Precio unitario: $", producto[1])
    print("Total: $", calcular_total_producto((producto, cantidad)))


# Mostrar descuento

if codigo.upper() == "FIESTA10":
    print("\nCodigo FIESTA10 aplicado correctamente.")
elif codigo != "":
    print("\nCodigo de descuento no valido.")


# Mostrar total final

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
