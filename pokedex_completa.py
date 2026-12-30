"""Pokédex completa (entrega final).

Pide el nombre de un Pokémon, lo consulta en la PokéAPI, muestra sus
estadísticas (peso, tamaño, tipos, habilidades y movimientos), muestra el
enlace de su imagen frontal y guarda sus datos en un archivo JSON
individual dentro de la carpeta "pokedex".

Requisito: pip install requests
"""

# Módulo para trabajar con carpetas y rutas del sistema
import os

# Librería para guardar los datos en formato JSON
import json

# Librería externa para hacer peticiones HTTP a la API
import requests

# URL base de la PokéAPI; al final se añade el nombre del Pokémon
URL_BASE = "https://pokeapi.co/api/v2/pokemon/"

# Carpeta donde se guardan los JSON y las imágenes
CARPETA = "pokedex"

# Segundos máximos de espera por petición, para evitar bloqueos
TIEMPO_ESPERA = 10

# Caracteres extra permitidos en nombres (ej.: "mr-mime", "ho-oh", "farfetchd")
CARACTERES_PERMITIDOS = " -'."

# Cantidad de movimientos que se muestran en consola (todos se guardan en el JSON)
MOVIMIENTOS_A_MOSTRAR = 10


def crear_carpeta(ruta=CARPETA):
    """Crea la carpeta indicada si todavía no existe.

    Args:
        ruta (str, opcional): Ruta de la carpeta. Por defecto es "pokedex".

    Returns:
        str: Ruta de la carpeta lista para usar.
    """
    # Solo se crea si no existe, así no hay error al repetir la consulta
    if not os.path.exists(ruta):
        os.makedirs(ruta)
    return ruta


def validar_nombre(texto):
    """Valida que el texto sea un nombre de Pokémon aceptable.

    Args:
        texto (str): Texto escrito por el usuario.

    Returns:
        str: Nombre limpio, en minúsculas y con guiones en lugar de espacios.

    Raises:
        ValueError: Si el texto está vacío o tiene caracteres prohibidos.
        TypeError: Si el usuario escribió solo un número.
    """
    # Se quitan los espacios al inicio y al final
    nombre = texto.strip()

    # Valor nulo: no escribió nada
    if nombre == "":
        raise ValueError("No escribiste nada. Escribe el nombre de un Pokémon.")

    # Número en lugar de texto: error personalizado
    try:
        float(nombre)
    except ValueError:
        pass  # No es un número, se sigue validando
    else:
        raise TypeError(
            f"'{nombre}' es un número. Un Pokémon se busca por su nombre, "
            "por ejemplo: Pikachu."
        )

    # Solo se aceptan letras y algunos signos propios de los nombres
    for caracter in nombre:
        if not (caracter.isalpha() or caracter in CARACTERES_PERMITIDOS):
            raise ValueError(
                f"El carácter '{caracter}' no está permitido. "
                "Usa solo letras, espacios, guiones, apóstrofes o puntos."
            )

    # La API usa minúsculas y guiones (ej.: "mr-mime")
    return nombre.lower().replace(" ", "-")


def consultar_pokemon(nombre, tiempo_espera=TIEMPO_ESPERA):
    """Consulta la PokéAPI y devuelve los datos del Pokémon.

    Args:
        nombre (str): Nombre ya validado del Pokémon.
        tiempo_espera (int, opcional): Segundos máximos de espera.
            Por defecto es 10.

    Returns:
        dict | None: JSON completo devuelto por la API, o None si el
            Pokémon no existe o hubo un error de conexión.
    """
    # Se construye la URL dinámica con el nombre ingresado
    url = f"{URL_BASE}{nombre}"

    try:
        # Petición GET con timeout para no quedarse esperando para siempre
        respuesta = requests.get(url, timeout=tiempo_espera)
    except requests.exceptions.Timeout:
        print("Error: la API tardó demasiado en responder. Intenta de nuevo.")
        return None
    except requests.exceptions.ConnectionError:
        print("Error: no hay conexión. Revisa tu internet.")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Error inesperado en la petición: {error}")
        return None

    # Se evalúa el código de estado de la respuesta
    if respuesta.status_code == 200:
        print("Pokémon encontrado")
        return respuesta.json()
    if respuesta.status_code == 404:
        print("Pokémon no encontrado")
        return None

    print(f"Respuesta inesperada de la API (código {respuesta.status_code}).")
    return None


def extraer_datos(datos_api):
    """Extrae del JSON de la API solo los datos que necesita la Pokédex.

    Args:
        datos_api (dict): JSON completo devuelto por la PokéAPI.

    Returns:
        dict: Diccionario con nombre, id, peso (kg), altura (m), tipos,
            habilidades, movimientos e imagen frontal.
    """
    return {
        "nombre": datos_api["name"],
        "id": datos_api["id"],
        # La API entrega el peso en hectogramos y la altura en decímetros
        "peso_kg": datos_api["weight"] / 10,
        "altura_m": datos_api["height"] / 10,
        "tipos": [t["type"]["name"] for t in datos_api["types"]],
        "habilidades": [h["ability"]["name"] for h in datos_api["abilities"]],
        "movimientos": [m["move"]["name"] for m in datos_api["moves"]],
        "imagen_frontal": datos_api["sprites"]["front_default"],
    }


def mostrar_datos(pokemon):
    """Muestra en consola las estadísticas del Pokémon.

    Args:
        pokemon (dict): Datos ya procesados por `extraer_datos`.

    Returns:
        None: La función solo imprime en pantalla.
    """
    movimientos = pokemon["movimientos"]

    print("\n" + "=" * 40)
    print(f"  {pokemon['nombre'].upper()}  (#{pokemon['id']})")
    print("=" * 40)
    print(f"Peso:         {pokemon['peso_kg']} kg")
    print(f"Altura:       {pokemon['altura_m']} m")
    print(f"Tipos:        {', '.join(pokemon['tipos'])}")
    print(f"Habilidades:  {', '.join(pokemon['habilidades'])}")
    print(f"Movimientos:  {len(movimientos)} en total, algunos:")
    for movimiento in movimientos[:MOVIMIENTOS_A_MOSTRAR]:
        print(f"   - {movimiento}")
    print(f"Imagen:       {pokemon['imagen_frontal']}")
    print("=" * 40)


def guardar_pokemon(pokemon, carpeta=CARPETA):
    """Guarda los datos del Pokémon en un archivo JSON individual.

    Args:
        pokemon (dict): Datos ya procesados por `extraer_datos`.
        carpeta (str, opcional): Carpeta de destino. Por defecto "pokedex".

    Returns:
        str: Ruta del archivo JSON creado.
    """
    # Se asegura de que la carpeta exista antes de guardar
    crear_carpeta(carpeta)

    # Un archivo por Pokémon: pokedex/pikachu.json
    ruta = os.path.join(carpeta, f"{pokemon['nombre']}.json")

    # Se guarda el JSON con sangría para que sea legible
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(pokemon, archivo, indent=4, ensure_ascii=False)

    print(f"Datos guardados en '{ruta}'")
    return ruta


def descargar_imagen(pokemon, carpeta=CARPETA, tiempo_espera=TIEMPO_ESPERA):
    """Descarga la imagen frontal del Pokémon (si la tiene).

    Args:
        pokemon (dict): Datos ya procesados por `extraer_datos`.
        carpeta (str, opcional): Carpeta base. Por defecto "pokedex".
        tiempo_espera (int, opcional): Segundos máximos de espera.

    Returns:
        str | None: Ruta de la imagen descargada, o None si no se pudo.
    """
    url = pokemon["imagen_frontal"]

    # Algunos Pokémon no tienen imagen frontal
    if not url:
        print("Este Pokémon no tiene imagen frontal disponible.")
        return None

    try:
        respuesta = requests.get(url, timeout=tiempo_espera)
        respuesta.raise_for_status()
    except requests.exceptions.RequestException:
        print("No se pudo descargar la imagen (el enlace sí se muestra arriba).")
        return None

    # Las imágenes se guardan en pokedex/imagenes/
    carpeta_imagenes = crear_carpeta(os.path.join(carpeta, "imagenes"))
    ruta = os.path.join(carpeta_imagenes, f"{pokemon['nombre']}.png")

    # Se escribe en modo binario porque una imagen no es texto
    with open(ruta, "wb") as archivo:
        archivo.write(respuesta.content)

    print(f"Imagen descargada en '{ruta}'")
    return ruta


def buscar(texto):
    """Ejecuta una búsqueda completa: validar, consultar, mostrar y guardar.

    Args:
        texto (str): Texto escrito por el usuario.

    Returns:
        None: La función imprime resultados y guarda archivos.

    Raises:
        ValueError: Si el nombre está vacío o tiene caracteres prohibidos.
        TypeError: Si el usuario escribió solo un número.
    """
    nombre = validar_nombre(texto)
    datos_api = consultar_pokemon(nombre)

    # Si no hay datos (no existe o hubo error), no se sigue procesando
    if datos_api is None:
        return

    pokemon = extraer_datos(datos_api)
    mostrar_datos(pokemon)
    guardar_pokemon(pokemon)
    descargar_imagen(pokemon)


def main():
    """Ejecuta el menú principal de la Pokédex."""
    print("=== POKÉDEX ===")

    try:
        # Ciclo del menú: se repite hasta que el usuario elija salir
        while True:
            print("\n1. Buscar Pokémon")
            print("2. Salir")
            opcion = input("Elige una opción: ").strip()

            if opcion == "2":
                break
            if opcion != "1":
                print("Opción no válida. Escribe 1 para buscar o 2 para salir.")
                continue

            # Bloque protegido: aquí pueden ocurrir los errores del usuario
            try:
                buscar(input("Nombre del Pokémon: "))
            except TypeError as error:
                print(f"Error de tipo de dato: {error}")
            except ValueError as error:
                print(f"Entrada no válida: {error}")

    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o Ctrl+D: se sale sin mostrar errores feos
        print("\nInterrupción detectada. Cerrando la Pokédex...")

    finally:
        # Se ejecuta siempre, haya o no errores
        print("¡Gracias por usar la Pokédex!")


# Punto de entrada: solo se ejecuta si el archivo se corre directamente
if __name__ == "__main__":
    main()
