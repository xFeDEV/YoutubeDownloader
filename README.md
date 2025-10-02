# 🎵 Descargador de YouTube

Aplicación con interfaz gráfica para descargar audio (MP3) y video (MP4) de YouTube en la mejor calidad posible.

## 📋 Características

- ✅ Interfaz gráfica intuitiva con Tkinter
- ✅ Descarga audio en formato MP3 (máxima calidad)
- ✅ Descarga video en formato MP4 (máxima calidad)
- ✅ Sistema de cola para múltiples descargas
- ✅ Registro en tiempo real de las operaciones
- ✅ Compatible con PyInstaller para crear ejecutables

## 🔧 Requisitos Previos

### 1. Python

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### 2. FFmpeg (REQUERIDO)

**Este proyecto requiere FFmpeg para funcionar**. Debes descargarlo e instalarlo manualmente:

#### Windows:

1. Descarga FFmpeg desde: https://github.com/BtbN/FFmpeg-Builds/releases
   - Descarga: `ffmpeg-master-latest-win64-gpl.zip`
2. Extrae el archivo ZIP
3. Copia los archivos `ffmpeg.exe` y `ffprobe.exe` de la carpeta `bin/` a una carpeta `bin/` en la raíz de este proyecto
4. La estructura debe quedar así:
   ```
   YoutubeDownloader/
   ├── bin/
   │   ├── ffmpeg.exe
   │   └── ffprobe.exe
   ├── descargador_gui.py
   └── ...
   ```

#### Linux:

1. Instala FFmpeg usando tu gestor de paquetes:

   ```bash
   # Ubuntu/Debian
   sudo apt-get install ffmpeg

   # Fedora
   sudo dnf install ffmpeg

   # Arch Linux
   sudo pacman -S ffmpeg
   ```

2. Copia los binarios a la carpeta `bin/`:
   ```bash
   mkdir -p bin
   cp $(which ffmpeg) bin/
   cp $(which ffprobe) bin/
   ```

#### macOS:

1. Instala FFmpeg con Homebrew:
   ```bash
   brew install ffmpeg
   ```
2. Copia los binarios:
   ```bash
   mkdir -p bin
   cp $(which ffmpeg) bin/
   cp $(which ffprobe) bin/
   ```

## 🚀 Instalación

1. **Clona el repositorio:**

   ```bash
   git clone https://github.com/xFeDEV/YoutubeDownloader.git
   cd YoutubeDownloader
   ```

2. **Crea un entorno virtual:**

   ```bash
   python -m venv .venv
   ```

3. **Activa el entorno virtual:**

   - **Windows:**

     ```bash
     .venv\Scripts\activate
     ```

   - **Linux/macOS:**
     ```bash
     source .venv/bin/activate
     ```

4. **Instala las dependencias:**

   ```bash
   pip install -r requirements.txt
   ```

5. **Instala tkinter (solo Linux):**
   ```bash
   sudo apt-get install python3-tk
   ```

## 📦 Uso

### Ejecutar con Python

```bash
python descargador_gui.py
```

### Crear Ejecutable con PyInstaller

```bash
pyinstaller --onefile --windowed --add-data "bin:bin" descargador_gui.py
```

El ejecutable se creará en la carpeta `dist/`.

## 💡 Cómo Usar la Aplicación

1. **Agregar a la cola:**

   - Pega la URL del video de YouTube
   - Selecciona el tipo (Audio o Video)
   - Haz clic en "Agregar a Cola"

2. **Gestionar la cola:**

   - Puedes agregar múltiples URLs
   - Elimina elementos seleccionándolos y haciendo clic en "Eliminar Seleccionado"
   - Limpia toda la cola con "Limpiar Cola"

3. **Iniciar descargas:**

   - Haz clic en "Iniciar Descargas"
   - El progreso se mostrará en el registro
   - Puedes detener las descargas en cualquier momento

4. **Descargas completadas:**
   - Los archivos se guardan en la carpeta `Musica_Descargada/`

## 📁 Estructura del Proyecto

```
YoutubeDownloader/
├── bin/                          # Binarios de FFmpeg (no incluidos en Git)
│   ├── ffmpeg.exe / ffmpeg      # Debes descargarlos manualmente
│   └── ffprobe.exe / ffprobe
├── Musica_Descargada/           # Carpeta de descargas (creada automáticamente)
├── descargador_gui.py           # Aplicación principal con GUI
├── descargador_musica.py        # Script original de consola
├── requirements.txt             # Dependencias de Python
└── README.md                    # Este archivo
```

## 📝 Dependencias

- `yt-dlp`: Librería para descargar videos de YouTube
- `tkinter`: Interfaz gráfica (incluida con Python)

## ⚠️ Notas Importantes

- **FFmpeg es obligatorio** para que la aplicación funcione correctamente
- Los binarios de FFmpeg NO están incluidos en el repositorio debido a su tamaño
- Asegúrate de tener permisos de ejecución en los binarios de FFmpeg (Linux/macOS)
- Las descargas respetan los derechos de autor - úsalo responsablemente

## 🛠️ Solución de Problemas

### Error: "FFmpeg no encontrado"

- Verifica que los binarios estén en la carpeta `bin/`
- En Linux/macOS, asegúrate de que tengan permisos de ejecución:
  ```bash
  chmod +x bin/ffmpeg bin/ffprobe
  ```

### Error al importar tkinter (Linux)

```bash
sudo apt-get install python3-tk
```

### Error de descarga

- Verifica tu conexión a internet
- Asegúrate de que la URL sea válida
- Actualiza yt-dlp: `pip install --upgrade yt-dlp`

## 📄 Licencia

Este proyecto es de código abierto. Úsalo libremente respetando los términos de servicio de YouTube.

## 👤 Autor

**Juan Fernando (xFeDEV)**

---

⭐ Si te gusta este proyecto, dale una estrella en GitHub!
