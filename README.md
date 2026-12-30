# Pokédex en Python

Proyecto final del curso **Fundamentos de Python** (Ucamp). Es una Pokédex de consola que consulta la [PokéAPI](https://pokeapi.co/), muestra las estadísticas de un Pokémon y guarda sus datos en un archivo JSON.

## Qué hace

- Muestra un menú de búsqueda que se repite hasta que el usuario decide salir.
- Valida lo que escribe el usuario (vacío, números o caracteres no permitidos) sin que el programa se cierre.
- Consulta la PokéAPI con una petición GET y revisa el código de estado (200 encontrado, 404 no encontrado).
- Muestra **peso, altura, tipos, habilidades y movimientos** del Pokémon.
- Muestra el **enlace de la imagen frontal** (sprite) y además la descarga.
- Guarda los datos reales en un **archivo JSON individual** dentro de la carpeta `pokedex`.

## Librerías necesarias

| Librería | Tipo | Para qué se usa |
|---|---|---|
| `requests` | Externa (se instala) | Peticiones HTTP a la API |
| `json` | Estándar | Guardar los datos en archivos `.json` |
| `os` | Estándar | Crear carpetas y construir rutas |

Instalación:

```bash
pip install -r requirements.txt
```

(o directamente `pip install requests`)

## Cómo ejecutarlo

```bash
python pokedex_completa.py
```

Ejemplo de uso:

```
=== POKÉDEX ===

1. Buscar Pokémon
2. Salir
Elige una opción: 1
Nombre del Pokémon: pikachu
Pokémon encontrado

========================================
  PIKACHU  (#25)
========================================
Peso:         6.0 kg
Altura:       0.4 m
Tipos:        electric
Habilidades:  static, lightning-rod
Movimientos:  ... en total, algunos:
   - ...
Imagen:       https://raw.githubusercontent.com/PokeAPI/sprites/...
========================================
Datos guardados en 'pokedex/pikachu.json'
Imagen descargada en 'pokedex/imagenes/pikachu.png'
```

## Capturas de pantalla

### Búsqueda exitosa

![Búsqueda exitosa](capturas/busqueda_exitosa.png)

### Manejo de errores

![Manejo de errores](capturas/errores.png)

### Archivo JSON generado

![Archivo JSON](capturas/json_generado.png)

## Estructura del proyecto

```
.
├── pokedex_completa.py      # código principal
├── requirements.txt         # librerías necesarias
├── README.md                # este archivo
├── capturas/                # evidencias (capturas de pantalla)
└── pokedex/                 # se crea automáticamente
    ├── pikachu.json         # un JSON por cada Pokémon consultado
    └── imagenes/
        └── pikachu.png
```

## Ejemplo del JSON generado

```json
{
    "nombre": "pikachu",
    "id": 25,
    "peso_kg": 6.0,
    "altura_m": 0.4,
    "tipos": ["electric"],
    "habilidades": ["static", "lightning-rod"],
    "movimientos": ["mega-punch", "pay-day", "..."],
    "imagen_frontal": "https://raw.githubusercontent.com/PokeAPI/sprites/..."
}
```

## Cómo está organizado el código

| Función | Qué hace |
|---|---|
| `crear_carpeta` | Crea una carpeta si no existe |
| `validar_nombre` | Revisa que el nombre no esté vacío, no sea un número y no tenga caracteres prohibidos |
| `consultar_pokemon` | Hace la petición GET con timeout y evalúa el `status_code` |
| `extraer_datos` | Toma del JSON de la API solo los datos necesarios |
| `mostrar_datos` | Imprime las estadísticas en consola |
| `guardar_pokemon` | Guarda el archivo JSON individual |
| `descargar_imagen` | Descarga el sprite frontal |
| `buscar` | Une todos los pasos de una búsqueda |
| `main` | Menú principal con manejo de interrupciones |

## Lo que aprendí

**Consumo de APIs:** una API es una dirección web que devuelve datos en lugar de una página. Aprendí a construir la URL dinámica, hacer una petición GET con `requests` y leer el `status_code` para saber si todo salió bien (200) o si el recurso no existe (404). También que siempre hay que poner un `timeout`, porque sin él el programa puede quedarse esperando para siempre si la API no responde. Además, descubrí que los datos de la API vienen en otras unidades (el peso en hectogramos y la altura en decímetros) y hay que convertirlos.

**Manejo de archivos:** con `os` aprendí a crear carpetas solo si no existen y a armar rutas que funcionan en cualquier sistema. Con `json` aprendí a convertir diccionarios de Python en archivos legibles (`indent=4`) y a escribir en modo binario para guardar imágenes.

**Excepciones:** `try/except/finally` permite que el programa responda a errores del usuario o de la conexión con mensajes claros, en lugar de cerrarse con un error. También aprendí a lanzar mis propios errores con `raise` para validar la entrada.

**Funciones y organización:** dividir el programa en funciones pequeñas, cada una con una sola tarea y su docstring, hizo el código más fácil de probar, corregir y reutilizar.

## Autor

HAROLD GARZON
