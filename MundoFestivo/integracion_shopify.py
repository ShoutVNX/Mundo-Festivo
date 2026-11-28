
# INTEGRACION SHOPIFY - MUNDO FESTIVO

import json
import urllib.request
import urllib.error
import webbrowser


# Direccion de la tienda
TIENDA = "gmgvmg-cw.myshopify.com"

# Version de Shopify Storefront API
VERSION_API = "2026-10"

# Identificadores de variantes de Shopify
PRODUCTOS = (
    67848682537270,
    67848688763190,
    67848730870070,
    67848737227062,
    67848748138806
)


# Funcion para crear un carrito mediante la API de Shopify

def generar_enlace_shopify(cantidades, codigo=""):

    elementos = []

    for i in range(len(PRODUCTOS)):

        cantidad = cantidades[i]

        if cantidad > 0:

            elementos.append({
                "merchandiseId": "gid://shopify/ProductVariant/" + str(PRODUCTOS[i]),
                "quantity": cantidad
            })

    if len(elementos) == 0:
        return None

    # Direccion de la API
    url = "https://" + TIENDA + "/api/" + VERSION_API + "/graphql.json"

    # Consulta GraphQL para crear el carrito
    consulta = """
    mutation CrearCarrito($input: CartInput!) {
        cartCreate(input: $input) {
            cart {
                id
                checkoutUrl
            }
            userErrors {
                field
                message
            }
        }
    }
    """

    # Datos que se enviaran a Shopify
    datos_carrito = {
        "lines": elementos
    }

    if codigo.upper() == "FIESTA10":
        datos_carrito["discountCodes"] = ["FIESTA10"]

    datos = {
        "query": consulta,
        "variables": {
            "input": datos_carrito
        }
    }

    # Preparar solicitud HTTP
    contenido = json.dumps(datos).encode("utf-8")

    solicitud = urllib.request.Request(
        url,
        data=contenido,
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:

        # Enviar solicitud a Shopify
        respuesta = urllib.request.urlopen(solicitud, timeout=30)

        resultado = json.loads(respuesta.read().decode("utf-8"))

        # Comprobar errores de GraphQL
        if "errors" in resultado:
            raise RuntimeError(str(resultado["errors"]))

        carrito = resultado["data"]["cartCreate"]

        # Comprobar errores al crear el carrito
        if carrito["userErrors"]:
            mensajes = []

            for error in carrito["userErrors"]:
                mensajes.append(error["message"])

            raise RuntimeError("; ".join(mensajes))

        # Obtener enlace de checkout creado por Shopify
        enlace = carrito["cart"]["checkoutUrl"]

        # Abrir automaticamente el checkout en el navegador
        webbrowser.open(enlace)

        return enlace

    except urllib.error.HTTPError as error:

        detalle = error.read().decode("utf-8")
        raise RuntimeError("Error HTTP de Shopify: " + detalle)

    except urllib.error.URLError as error:

        raise RuntimeError("No se pudo conectar con Shopify: " + str(error.reason))
