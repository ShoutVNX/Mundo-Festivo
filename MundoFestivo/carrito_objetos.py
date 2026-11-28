
# CARRITO EVENTO ESPECIAL - MUNDO FESTIVO
# VERSION ORIENTADA A OBJETOS

from integracion_shopify import generar_enlace_shopify


# Clase que representa un producto

class Producto:

    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_producto(self):
        print("Producto:", self.nombre)
        print("Precio: $", self.precio)
        print("Stock disponible:", self.stock)

    def calcular_total(self, cantidad):
        return self.precio * cantidad


# Clase que representa el carrito de compras

class Carrito:

    def __init__(self, productos, invitados):
        self.productos = productos
        self.invitados = invitados
        self.cantidades = self.calcular_cantidades()

    def calcular_cantidades(self):
        return [
            1,
            1,
            (self.invitados + 9) // 10,
            1,
            (self.invitados + 19) // 20
        ]

    def revisar_stock(self):
        for i in range(len(self.productos)):
            if self.cantidades[i] > self.productos[i].stock:
                faltantes = self.cantidades[i] - self.productos[i].stock
                print("Stock insuficiente:", self.productos[i].nombre)
                print("Unidades faltantes:", faltantes)
                self.cantidades[i] = self.productos[i].stock
            else:
                print("Stock disponible:", self.productos[i].nombre)

    def modo_interactivo(self):
        print("\nSe utilizara el modo interactivo.")
        print("Presione Enter para mantener la cantidad recomendada.")

        for i in range(len(self.productos)):
            producto = self.productos[i]

            print("\nProducto:", producto.nombre)
            print("Cantidad recomendada:", self.cantidades[i])
            print("Stock disponible:", producto.stock)

            nueva_cantidad = input("Ingrese nueva cantidad: ")

            if nueva_cantidad != "":
                try:
                    nueva_cantidad = int(nueva_cantidad)

                    if 0 <= nueva_cantidad <= producto.stock:
                        self.cantidades[i] = nueva_cantidad
                    else:
                        print("Cantidad no valida. Se mantiene la anterior.")

                except ValueError:
                    print("Debe ingresar un numero entero. Se mantiene la cantidad anterior.")

    def mostrar_resumen(self, codigo):
        subtotal = 0

        print("\n===== RESUMEN DEL CARRITO =====")

        for i in range(len(self.productos)):
            producto = self.productos[i]
            cantidad = self.cantidades[i]
            total_producto = producto.calcular_total(cantidad)

            subtotal += total_producto

            print("\nProducto:", producto.nombre)
            print("Cantidad:", cantidad)
            print("Precio unitario: $", producto.precio)
            print("Total: $", total_producto)

        descuento = 0

        if codigo.upper() == "FIESTA10":
            descuento = self.cantidades[4] * self.productos[4].precio * 0.10
            print("\nCodigo FIESTA10 aplicado correctamente.")
        elif codigo != "":
            print("\nCodigo de descuento no valido.")

        total = subtotal - descuento

        print("\n========== RESUMEN FINAL ==========")
        print("Subtotal: $", subtotal)
        print("Descuento: $", int(descuento))
        print("TOTAL FINAL: $", int(total))
        print("===================================")


# Crear los productos de la tienda

productos = [
    Producto("Pack de globos", 2990, 20),
    Producto("Guirnalda decorativa", 3490, 15),
    Producto("Set de platos y vasos", 4990, 15),
    Producto("Velas para cumpleaños", 1490, 30),
    Producto("Kit de decoracion", 12990, 10)
]


# Mostrar catalogo

print("===== MUNDO FESTIVO =====")
print("CATALOGO DE PRODUCTOS")
print()

for producto in productos:
    producto.mostrar_producto()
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


# Crear carrito

carrito = Carrito(productos, invitados)

print("\nCantidad de invitados:", invitados)

print("\n===== CANTIDADES RECOMENDADAS =====")

for i in range(len(productos)):
    print(productos[i].nombre, ":", carrito.cantidades[i])


# Revisar stock

print("\n===== REVISION DE STOCK =====")
carrito.revisar_stock()

print("\nCantidades finales:")

for i in range(len(productos)):
    print(productos[i].nombre, ":", carrito.cantidades[i])


# Seleccionar modalidad

print("\n===== MODO DE FUNCIONAMIENTO =====")
print("1. Modo automatico")
print("2. Modo interactivo")

opcion = input("Seleccione una opcion: ")

if opcion == "1":
    print("\nSe utilizara el modo automatico.")

elif opcion == "2":
    carrito.modo_interactivo()

else:
    print("Opcion no valida. Se utilizara el modo automatico.")


# Solicitar codigo de descuento

codigo = input("\nIngrese codigo de descuento (si tiene): ")


# Mostrar resumen final

carrito.mostrar_resumen(codigo)


# Generar enlace para continuar la compra en Shopify

enlace = generar_enlace_shopify(carrito.cantidades, codigo)

if enlace is not None:
    print("\n===== CONTINUAR COMPRA EN SHOPIFY =====")
    print("Enlace:", enlace)
else:
    print("\nEl carrito esta vacio.")
