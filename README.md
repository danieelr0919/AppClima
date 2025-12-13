# 🌤️ Clima App

Aplicación de escritorio para consultar el clima actual de cualquier ciudad del mundo, desarrollada con Python y Flet.

## 📋 Descripción

Clima App es una aplicación GUI intuitiva que te permite buscar información meteorológica actual de cualquier ciudad. La aplicación utiliza la API de OpenWeatherMap para obtener datos en tiempo real del clima.

## ✨ Características

- 🔍 Búsqueda de clima por nombre de ciudad
- 📊 Información detallada del clima actual
- 🎨 Interfaz moderna y fácil de usar
- ⚡ Respuesta rápida con indicador de carga
- 🌍 Soporte para ciudades de todo el mundo

## 📦 Requisitos Previos

Antes de instalar la aplicación, asegúrate de tener instalado:

- **Python 3.8 o superior** ([Descargar Python](https://www.python.org/downloads/))
- **pip** (normalmente viene incluido con Python)

## 🚀 Instalación

### 1. Clonar o descargar el repositorio

Si tienes el código en un repositorio, clónalo:

```bash
git clone <url-del-repositorio>
cd AppClima-1
```

O simplemente navega a la carpeta del proyecto si ya la tienes descargada.

### 2. Crear un entorno virtual (Recomendado)

Es recomendable crear un entorno virtual para aislar las dependencias del proyecto:

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

Instala las dependencias necesarias usando pip:

```bash
pip install -r requirements.txt
```

Esto instalará:
- `flet` - Framework para crear aplicaciones GUI
- `requests` - Biblioteca para hacer peticiones HTTP
- `python-dotenv` - Para gestionar variables de entorno

### 4. Configurar API Key

La aplicación utiliza la API de OpenWeatherMap. Necesitas una API key gratuita:

1. Ve a [OpenWeatherMap](https://openweathermap.org/api) y crea una cuenta gratuita
2. Obtén tu API key desde el [dashboard](https://home.openweathermap.org/api_keys)
3. Crea un archivo `.env` en la raíz del proyecto:

```bash
# En Windows (PowerShell)
New-Item -Path .env -ItemType File

# En Linux/Mac
touch .env
```

4. Agrega tu API key al archivo `.env`:

```
WEATHER_API_KEY=tu_api_key_aqui
```

**Nota:** La aplicación viene con una API key de ejemplo en `config/settings.py`, pero es recomendable usar tu propia key para un mejor rendimiento y límites de uso.

## ▶️ Uso

### Ejecutar la aplicación

Una vez configurado todo, ejecuta la aplicación:

```bash
python main.py
```

### Cómo usar la aplicación

1. Al iniciar, la aplicación mostrará el clima de la ciudad por defecto (Medellín)
2. Escribe el nombre de una ciudad en la barra de búsqueda
3. Presiona Enter o haz clic en el botón de búsqueda
4. La aplicación mostrará:
   - Temperatura actual
   - Descripción del clima
   - Sensación térmica
   - Humedad
   - Velocidad del viento
   - Y más información relevante

### Ejemplos de ciudades

Puedes buscar cualquier ciudad del mundo:
- Madrid
- New York
- Tokyo
- Buenos Aires
- Londres

## 📁 Estructura del Proyecto

```
AppClima-1/
│
├── componentes/          # Componentes de la interfaz
│   ├── search_bar.py    # Barra de búsqueda
│   └── weather_card.py  # Tarjeta de información del clima
│
├── config/              # Configuración
│   └── settings.py      # Variables de configuración y API keys
│
├── services/            # Servicios de datos
│   └── weather_services.py  # Lógica para obtener datos del clima
│
├── utils/               # Utilidades
│   └── helpers.py       # Funciones auxiliares
│
├── main.py              # Archivo principal de la aplicación
├── requirements.txt     # Dependencias del proyecto
└── README.md           # Este archivo
```

## 🔧 Configuración Avanzada

### Cambiar ciudad por defecto

Puedes modificar la ciudad que se muestra al iniciar editando `config/settings.py`:

```python
DEFAULT_CITY = "TuCiudad"
```

### Cambiar título de la aplicación

También puedes cambiar el título en `config/settings.py`:

```python
APP_TITLE = "Mi Clima App"
```

## 🐛 Solución de Problemas

### Error: "No se pudo obtener el clima"

- Verifica que tienes conexión a internet
- Confirma que el nombre de la ciudad está escrito correctamente
- Asegúrate de que tu API key es válida en el archivo `.env`

### Error al instalar dependencias

Si tienes problemas al instalar las dependencias:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### La aplicación no se abre

- Verifica que tienes Python 3.8 o superior instalado:
  ```bash
  python --version
  ```
- Asegúrate de tener todas las dependencias instaladas
- Revisa que estás ejecutando el comando desde el directorio correcto

## 📝 Licencia

Este proyecto es de código abierto y está disponible para uso personal y educativo.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar la aplicación:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaFuncionalidad`)
3. Commit tus cambios (`git commit -m 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/NuevaFuncionalidad`)
5. Abre un Pull Request

## 📞 Soporte

Si tienes preguntas o problemas, puedes:
- Abrir un issue en el repositorio
- Revisar la documentación de [Flet](https://flet.dev/)
- Consultar la documentación de [OpenWeatherMap API](https://openweathermap.org/api)

---

¡Disfruta consultando el clima! 🌈

