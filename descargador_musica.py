import yt_dlp
import os
import sys

def obtener_ruta_ffmpeg():
    """
    Determina la ruta al ejecutable de FFmpeg según el sistema operativo
    y si está empaquetado con PyInstaller o no.
    
    Returns:
        str: Ruta completa al ejecutable de ffmpeg.
    """
    # Determinar la ruta base (PyInstaller o directorio actual)
    if getattr(sys, 'frozen', False):
        # El script está empaquetado con PyInstaller
        ruta_base = sys._MEIPASS
    else:
        # El script se está ejecutando normalmente
        ruta_base = os.path.dirname(os.path.abspath(__file__))
    
    # Determinar el nombre del ejecutable según el sistema operativo
    if os.name == 'nt':  # Windows
        nombre_ffmpeg = 'ffmpeg.exe'
    else:  # Linux, macOS, etc.
        nombre_ffmpeg = 'ffmpeg'
    
    # Construir la ruta completa a ffmpeg
    ruta_ffmpeg = os.path.join(ruta_base, 'bin', nombre_ffmpeg)
    
    return ruta_ffmpeg

def descargar_musica_alta_calidad(url, ruta_salida='.'):
    """
    Descarga el audio de un video de YouTube en la más alta calidad posible y lo guarda como un archivo MP3.

    Args:
        url (str): La URL del video de YouTube.
        ruta_salida (str, optional): El directorio donde se guardará el archivo de audio. 
                                     Por defecto es el directorio actual.
    """
    # Obtener la ruta de ffmpeg
    ruta_ffmpeg = obtener_ruta_ffmpeg()
    
    opciones_ydl = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '0',
        }],
        'outtmpl': os.path.join(ruta_salida, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'ffmpeg_location': ruta_ffmpeg,
    }

    try:
        with yt_dlp.YoutubeDL(opciones_ydl) as ydl:
            info_dict = ydl.extract_info(url, download=True)
            print(f"\nDescarga completada: {info_dict['title']}.mp3")
            print(f"Guardado en: {os.path.abspath(ruta_salida)}")

    except Exception as e:
        print(f"\nOcurrió un error: {e}")

if __name__ == '__main__':
    # Crea una carpeta para las descargas si no existe
    carpeta_descargas = "Musica_Descargada"
    if not os.path.exists(carpeta_descargas):
        os.makedirs(carpeta_descargas)

    video_url = input("Ingrese la URL del video de YouTube que desea descargar como MP3: ")
    descargar_musica_alta_calidad(video_url, carpeta_descargas)