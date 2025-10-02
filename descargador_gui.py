import yt_dlp
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
from queue import Queue
from datetime import datetime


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


class DescargadorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Descargador de YouTube Juan Fernando - Audio/Video")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Cola de descargas
        self.cola_descargas = Queue()
        self.descargando = False
        self.detener_descarga = False
        
        # Crear interfaz
        self.crear_widgets()
        
        # Crear carpeta de descargas
        self.carpeta_descargas = "Musica_Descargada"
        if not os.path.exists(self.carpeta_descargas):
            os.makedirs(self.carpeta_descargas)
    
    def crear_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        titulo = ttk.Label(main_frame, text="Descargador de YouTube", 
                          font=('Arial', 16, 'bold'))
        titulo.grid(row=0, column=0, columnspan=3, pady=10)
        
        # URL Input
        ttk.Label(main_frame, text="URL del Video:").grid(row=1, column=0, 
                                                           sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=50)
        self.url_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        
        # Botón agregar a cola
        self.btn_agregar = ttk.Button(main_frame, text="Agregar a Cola", 
                                      command=self.agregar_a_cola)
        self.btn_agregar.grid(row=1, column=2, pady=5, padx=5)
        
        # Tipo de descarga
        ttk.Label(main_frame, text="Tipo de Descarga:").grid(row=2, column=0, 
                                                              sticky=tk.W, pady=5)
        self.tipo_descarga = tk.StringVar(value="audio")
        
        frame_radio = ttk.Frame(main_frame)
        frame_radio.grid(row=2, column=1, sticky=tk.W, pady=5)
        
        ttk.Radiobutton(frame_radio, text="Audio (MP3)", variable=self.tipo_descarga,
                       value="audio").pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(frame_radio, text="Video (MP4)", variable=self.tipo_descarga,
                       value="video").pack(side=tk.LEFT, padx=10)
        
        # Separador
        ttk.Separator(main_frame, orient='horizontal').grid(row=3, column=0, 
                                                            columnspan=3, 
                                                            sticky=(tk.W, tk.E), 
                                                            pady=10)
        
        # Lista de cola
        ttk.Label(main_frame, text="Cola de Descargas:", 
                 font=('Arial', 11, 'bold')).grid(row=4, column=0, 
                                                  sticky=tk.W, pady=5)
        
        # Frame para la lista
        frame_lista = ttk.Frame(main_frame)
        frame_lista.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), 
                        pady=5)
        frame_lista.columnconfigure(0, weight=1)
        frame_lista.rowconfigure(0, weight=1)
        
        # Scrollbar para la lista
        scrollbar_lista = ttk.Scrollbar(frame_lista)
        scrollbar_lista.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Listbox para mostrar la cola
        self.lista_cola = tk.Listbox(frame_lista, height=8, 
                                      yscrollcommand=scrollbar_lista.set)
        self.lista_cola.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_lista.config(command=self.lista_cola.yview)
        
        # Botones de control de cola
        frame_botones_cola = ttk.Frame(main_frame)
        frame_botones_cola.grid(row=6, column=0, columnspan=3, pady=5)
        
        self.btn_eliminar = ttk.Button(frame_botones_cola, text="Eliminar Seleccionado",
                                       command=self.eliminar_de_cola)
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar = ttk.Button(frame_botones_cola, text="Limpiar Cola",
                                      command=self.limpiar_cola)
        self.btn_limpiar.pack(side=tk.LEFT, padx=5)
        
        # Separador
        ttk.Separator(main_frame, orient='horizontal').grid(row=7, column=0, 
                                                            columnspan=3, 
                                                            sticky=(tk.W, tk.E), 
                                                            pady=10)
        
        # Botones de descarga
        frame_botones = ttk.Frame(main_frame)
        frame_botones.grid(row=8, column=0, columnspan=3, pady=10)
        
        self.btn_iniciar = ttk.Button(frame_botones, text="Iniciar Descargas",
                                      command=self.iniciar_descargas, 
                                      style='Accent.TButton')
        self.btn_iniciar.pack(side=tk.LEFT, padx=5)
        
        self.btn_detener = ttk.Button(frame_botones, text="Detener",
                                      command=self.detener_descargas, 
                                      state='disabled')
        self.btn_detener.pack(side=tk.LEFT, padx=5)
        
        # Barra de progreso
        ttk.Label(main_frame, text="Progreso:").grid(row=9, column=0, 
                                                     sticky=tk.W, pady=5)
        self.progreso = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progreso.grid(row=9, column=1, columnspan=2, sticky=(tk.W, tk.E), 
                          pady=5, padx=5)
        
        # Área de log
        ttk.Label(main_frame, text="Registro:", 
                 font=('Arial', 11, 'bold')).grid(row=10, column=0, 
                                                  sticky=tk.W, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(main_frame, height=10, 
                                                  state='disabled', wrap=tk.WORD)
        self.log_text.grid(row=11, column=0, columnspan=3, 
                          sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Configurar peso de las filas para que se expandan
        main_frame.rowconfigure(5, weight=1)
        main_frame.rowconfigure(11, weight=2)
    
    def log(self, mensaje):
        """Agrega un mensaje al área de log con timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, f"[{timestamp}] {mensaje}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state='disabled')
    
    def agregar_a_cola(self):
        """Agrega una URL a la cola de descargas"""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Advertencia", "Por favor ingrese una URL")
            return
        
        tipo = self.tipo_descarga.get()
        tipo_texto = "Audio (MP3)" if tipo == "audio" else "Video (MP4)"
        
        # Agregar a la cola
        self.cola_descargas.put((url, tipo))
        
        # Agregar a la lista visual
        self.lista_cola.insert(tk.END, f"{tipo_texto} - {url}")
        
        # Limpiar entrada
        self.url_entry.delete(0, tk.END)
        
        self.log(f"Agregado a la cola: {tipo_texto} - {url}")
    
    def eliminar_de_cola(self):
        """Elimina el elemento seleccionado de la cola"""
        seleccion = self.lista_cola.curselection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un elemento para eliminar")
            return
        
        if self.descargando:
            messagebox.showwarning("Advertencia", 
                                 "No se puede eliminar mientras se está descargando")
            return
        
        indice = seleccion[0]
        self.lista_cola.delete(indice)
        
        # Reconstruir la cola
        nueva_cola = Queue()
        temp_lista = []
        
        while not self.cola_descargas.empty():
            temp_lista.append(self.cola_descargas.get())
        
        for i, item in enumerate(temp_lista):
            if i != indice:
                nueva_cola.put(item)
        
        self.cola_descargas = nueva_cola
        self.log("Elemento eliminado de la cola")
    
    def limpiar_cola(self):
        """Limpia toda la cola de descargas"""
        if self.descargando:
            messagebox.showwarning("Advertencia", 
                                 "No se puede limpiar mientras se está descargando")
            return
        
        self.cola_descargas = Queue()
        self.lista_cola.delete(0, tk.END)
        self.log("Cola limpiada")
    
    def iniciar_descargas(self):
        """Inicia el proceso de descargas desde la cola"""
        if self.cola_descargas.empty():
            messagebox.showinfo("Información", "La cola está vacía")
            return
        
        if self.descargando:
            messagebox.showwarning("Advertencia", "Ya hay una descarga en proceso")
            return
        
        self.descargando = True
        self.detener_descarga = False
        self.btn_iniciar.config(state='disabled')
        self.btn_detener.config(state='normal')
        self.btn_agregar.config(state='disabled')
        self.progreso.start(10)
        
        # Iniciar thread de descargas
        thread = threading.Thread(target=self.procesar_cola, daemon=True)
        thread.start()
    
    def detener_descargas(self):
        """Detiene el proceso de descargas"""
        self.detener_descarga = True
        self.log("Deteniendo descargas después de la descarga actual...")
        self.btn_detener.config(state='disabled')
    
    def procesar_cola(self):
        """Procesa todas las descargas en la cola"""
        total = self.cola_descargas.qsize()
        contador = 0
        
        while not self.cola_descargas.empty() and not self.detener_descarga:
            contador += 1
            url, tipo = self.cola_descargas.get()
            
            self.log(f"Procesando {contador}/{total}: {tipo.upper()} - {url}")
            
            # Realizar la descarga
            exito = self.descargar(url, tipo)
            
            if exito:
                # Eliminar de la lista visual
                self.root.after(0, lambda: self.lista_cola.delete(0))
            else:
                self.log(f"Error en la descarga, continuando con la siguiente...")
        
        # Finalizar
        self.root.after(0, self.finalizar_descargas)
    
    def descargar(self, url, tipo):
        """Realiza la descarga de un video o audio"""
        try:
            ruta_ffmpeg = obtener_ruta_ffmpeg()
            
            if tipo == "audio":
                opciones_ydl = {
                    'format': 'bestaudio/best',
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '0',
                    }],
                    'outtmpl': os.path.join(self.carpeta_descargas, '%(title)s.%(ext)s'),
                    'noplaylist': True,
                    'ffmpeg_location': ruta_ffmpeg,
                }
            else:  # video
                opciones_ydl = {
                    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                    'merge_output_format': 'mp4',
                    'outtmpl': os.path.join(self.carpeta_descargas, '%(title)s.%(ext)s'),
                    'noplaylist': True,
                    'ffmpeg_location': ruta_ffmpeg,
                }
            
            with yt_dlp.YoutubeDL(opciones_ydl) as ydl:
                info_dict = ydl.extract_info(url, download=True)
                nombre_archivo = f"{info_dict['title']}.{'mp3' if tipo == 'audio' else 'mp4'}"
                self.log(f"✓ Descarga completada: {nombre_archivo}")
                return True
                
        except Exception as e:
            self.log(f"✗ Error: {str(e)}")
            return False
    
    def finalizar_descargas(self):
        """Finaliza el proceso de descargas y restaura la interfaz"""
        self.descargando = False
        self.progreso.stop()
        self.btn_iniciar.config(state='normal')
        self.btn_detener.config(state='disabled')
        self.btn_agregar.config(state='normal')
        
        if self.detener_descarga:
            self.log("Descargas detenidas por el usuario")
        else:
            self.log("Todas las descargas completadas")
            messagebox.showinfo("Completado", 
                              f"Descargas finalizadas.\nArchivos guardados en: {os.path.abspath(self.carpeta_descargas)}")


def main():
    root = tk.Tk()
    app = DescargadorGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
