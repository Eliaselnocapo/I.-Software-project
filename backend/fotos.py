# backend/fotos.py
from PIL import Image
import os
import sys
import shutil
import tkinter as tk
from tkinter import filedialog
import uuid

def obtener_ruta_imagenes():
    """Obtiene la ruta donde se guardarán las imágenes"""
    
    # Detectar directorio base según el contexto
    if getattr(sys, 'frozen', False):
        # Ejecutable (.exe)
        directorio_base = os.path.dirname(sys.executable)
    else:
        # Desarrollo (ejecutando desde Python)
        directorio_base = os.path.dirname(os.path.abspath(__file__))
        # Subir un nivel para salir de la carpeta 'backend'
        directorio_base = os.path.dirname(directorio_base)
    
    # Configuración de pruebas
    MODO_PRUEBAS = True  # 👈 Cambia a False antes de crear el .exe
    
    if MODO_PRUEBAS and not getattr(sys, 'frozen', False):
        # Ruta de pruebas (solo en desarrollo)
        ruta_pruebas = r''
        print(f"🔍 MODO PRUEBAS - Usando ruta: {ruta_pruebas}")
        if not os.path.exists(ruta_pruebas):
            os.makedirs(ruta_pruebas)
            print(f"✅ Carpeta creada: {ruta_pruebas}")
        return ruta_pruebas
    else:
        # Ruta para producción/ejecutable
        ruta_imagenes = os.path.join(directorio_base, 'imagenes')
        if not os.path.exists(ruta_imagenes):
            os.makedirs(ruta_imagenes)
        return ruta_imagenes

def guardar_imagen_redimensionada(ruta_origen, carpeta_destino=None, ancho=180, alto=150):
    """
    Guarda una imagen redimensionada en la carpeta destino.
    Devuelve el nombre del archivo guardado.
    """
    if carpeta_destino is None:
        carpeta_destino = obtener_ruta_imagenes()
    
    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)
    
    nombre_archivo = os.path.basename(ruta_origen)
    ruta_destino = os.path.join(carpeta_destino, nombre_archivo)

    try:
        # Abrir imagen, redimensionar y guardar
        with Image.open(ruta_origen) as img:
            # Convertir a RGB si es necesario (para evitar problemas con PNG transparentes)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Crear fondo blanco
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            img.thumbnail((ancho, alto), Image.Resampling.LANCZOS)
            img.save(ruta_destino, 'JPEG', quality=85)
        
        return nombre_archivo
    except Exception as e:
        print(f"Error al guardar imagen: {e}")
        return None

def seleccionar_y_guardar_imagen(id_animal=None, carpeta_destino=None, ancho=180, alto=150):
    """
    Abre un diálogo para seleccionar una imagen, la redimensiona y guarda.
    
    Si se proporciona id_animal, nombra la imagen con ese ID para fácil identificación.
    Devuelve la ruta completa de la imagen guardada o None si se canceló.
    """
    if carpeta_destino is None:
        carpeta_destino = obtener_ruta_imagenes()
    
    print(f"🔍 DEBUG: Carpeta destino: {carpeta_destino}")
    print(f"🔍 DEBUG: ID animal: {id_animal}")
    
    # Crear una ventana temporal para el selector de archivos
    try:
        # Intentar usar la ventana padre si existe
        root = tk._default_root
        if root is None:
            root = tk.Tk()
            root.withdraw()  # Ocultar ventana principal
            created_root = True
        else:
            created_root = False
    except:
        root = tk.Tk()
        root.withdraw()
        created_root = True
    
    try:
        # Abrir diálogo para seleccionar archivo
        ruta_imagen_origen = filedialog.askopenfilename(
            title="Seleccionar imagen del animal",
            filetypes=[
                ("Imágenes", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff"),
                ("JPEG", "*.jpg *.jpeg"),
                ("PNG", "*.png"),
                ("Todos los archivos", "*.*")
            ],
            parent=root
        )
        
        print(f"🔍 DEBUG: Imagen seleccionada: {ruta_imagen_origen}")
        
        # Si el usuario cancela, devolver None
        if not ruta_imagen_origen:
            print("❌ Usuario canceló la selección")
            return None
        
        # Crear directorio de destino si no existe
        if not os.path.exists(carpeta_destino):
            os.makedirs(carpeta_destino)
            print(f"✅ Carpeta creada: {carpeta_destino}")
        
        # Generar nombre de archivo basado en ID o aleatorio
        if id_animal:
            # Si hay ID, usar formato "animal_ID.jpg"
            nombre_archivo = f"animal_{id_animal}.jpg"
        else:
            # Si no hay ID, generar nombre único
            nombre_archivo = f"animal_{uuid.uuid4().hex[:8]}.jpg"
        
        ruta_destino = os.path.join(carpeta_destino, nombre_archivo)
        print(f"🔍 DEBUG: Ruta destino: {ruta_destino}")
        
        # NUEVO SISTEMA DE BACKUP - No borrar imágenes anteriores
        if os.path.exists(ruta_destino):
            # Crear nombre de backup con timestamp para que sea único
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_base, extension = os.path.splitext(nombre_archivo)
            backup_nombre = f"{nombre_base}_backup_{timestamp}{extension}"
            backup_ruta = os.path.join(carpeta_destino, backup_nombre)
            
            # Mover la imagen existente al backup (no eliminar)
            os.rename(ruta_destino, backup_ruta)
            print(f"🔄 Backup creado con timestamp: {backup_ruta}")
        else:
            print(f"✅ No existe imagen previa, creando nueva: {ruta_destino}")
        
        # Redimensionar y guardar la imagen
        try:
            with Image.open(ruta_imagen_origen) as img:
                print(f"🔍 DEBUG: Imagen original - Tamaño: {img.size}, Modo: {img.mode}")
                
                # Convertir a RGB si es necesario
                if img.mode in ('RGBA', 'LA', 'P'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background
                    print("🔄 Imagen convertida a RGB")
                
                # Redimensionar manteniendo proporción
                img.thumbnail((ancho, alto), Image.Resampling.LANCZOS)
                print(f"🔍 DEBUG: Imagen redimensionada - Nuevo tamaño: {img.size}")
                
                # Guardar imagen
                img.save(ruta_destino, 'JPEG', quality=85)
                print(f"✅ Imagen guardada exitosamente: {ruta_destino}")
                
                # Verificar que el archivo se guardó correctamente
                if os.path.exists(ruta_destino):
                    file_size = os.path.getsize(ruta_destino)
                    print(f"✅ Verificación: Archivo existe, tamaño: {file_size} bytes")
                    return ruta_destino  # Devolver ruta completa
                else:
                    print("❌ Error: El archivo no se guardó correctamente")
                    return None
                    
        except Exception as e:
            print(f"❌ Error al procesar la imagen: {e}")
            return None
            
    except Exception as e:
        print(f"❌ Error general en seleccionar_y_guardar_imagen: {e}")
        return None
            
    finally:
        # Limpiar ventana temporal si la creamos
        if created_root:
            try:
                root.destroy()
            except:
                pass

def mostrar_imagen_en_canvas(canvas, ruta_imagen, ancho=180, alto=150):
    """
    Muestra una imagen en un canvas de tkinter.
    Si la imagen no existe, muestra un placeholder.
    """
    try:
        from PIL import ImageTk
        
        print(f"🔍 DEBUG mostrar_imagen: {ruta_imagen}")
        
        # Verificar si la ruta existe
        if ruta_imagen and os.path.exists(ruta_imagen):
            print(f"✅ Imagen encontrada: {ruta_imagen}")
            
            # Cargar y redimensionar imagen
            imagen = Image.open(ruta_imagen)
            
            # Calcular dimensiones manteniendo proporción
            img_width, img_height = imagen.size
            aspect_ratio = img_width / img_height
            
            if aspect_ratio > ancho / alto:
                # Imagen más ancha que el canvas
                new_width = ancho
                new_height = int(ancho / aspect_ratio)
            else:
                # Imagen más alta que el canvas
                new_height = alto
                new_width = int(alto * aspect_ratio)
            
            imagen = imagen.resize((new_width, new_height), Image.Resampling.LANCZOS)
            foto = ImageTk.PhotoImage(imagen)
            
            # Limpiar canvas y mostrar imagen centrada
            canvas.delete("all")
            x_center = ancho // 2
            y_center = alto // 2
            canvas.create_image(x_center, y_center, image=foto)
            canvas.image = foto  # Mantener referencia para evitar garbage collection
            print("✅ Imagen mostrada en canvas")
            
        else:
            # Mostrar placeholder si no hay imagen
            print(f"❌ Imagen no encontrada: {ruta_imagen}")
            mostrar_placeholder(canvas, ancho, alto, "Sin imagen")
            
    except Exception as e:
        print(f"❌ Error al mostrar imagen: {e}")
        # Mostrar placeholder en caso de error
        mostrar_placeholder(canvas, ancho, alto, "Error al cargar")

def mostrar_placeholder(canvas, ancho, alto, texto="Sin imagen"):
    """Muestra un placeholder en el canvas"""
    canvas.delete("all")
    # Fondo gris claro
    canvas.create_rectangle(2, 2, ancho-2, alto-2, fill="#f0f0f0", outline="#cccccc")
    # Texto centrado
    canvas.create_text(ancho//2, alto//2, text=texto, fill="#666666", 
                      font=("Arial", 10, "italic"))

def obtener_ruta_relativa_imagen(ruta_completa):
    """
    Convierte una ruta completa a una ruta relativa para guardar en la base de datos.
    Esto es útil para mantener portabilidad.
    """
    try:
        if not ruta_completa:
            return None
            
        # Obtener directorio base de imágenes
        directorio_imagenes = obtener_ruta_imagenes()
        
        # Si la ruta está dentro del directorio de imágenes, devolver ruta relativa
        if ruta_completa.startswith(directorio_imagenes):
            return os.path.relpath(ruta_completa, directorio_imagenes)
        else:
            # Si no, devolver el nombre del archivo
            return os.path.basename(ruta_completa)
            
    except Exception as e:
        print(f"Error al obtener ruta relativa: {e}")
        return os.path.basename(ruta_completa) if ruta_completa else None

def obtener_ruta_completa_imagen(ruta_relativa):
    """
    Convierte una ruta relativa (guardada en BD) a ruta completa para cargar la imagen.
    """
    try:
        if not ruta_relativa:
            return None
            
        print(f"🔍 DEBUG obtener_ruta_completa: Entrada = {ruta_relativa}")
            
        # Si ya es una ruta completa y existe, devolverla
        if os.path.isabs(ruta_relativa):
            print(f"🔍 DEBUG: Es ruta absoluta: {ruta_relativa}")
            if os.path.exists(ruta_relativa):
                print(f"✅ DEBUG: Ruta absoluta existe")
                return ruta_relativa
            else:
                print(f"❌ DEBUG: Ruta absoluta no existe")
                return None
            
        # Construir ruta completa desde ruta relativa
        directorio_imagenes = obtener_ruta_imagenes()
        print(f"🔍 DEBUG: Directorio base: {directorio_imagenes}")
        
        # Si la ruta relativa ya contiene 'imagenes', no agregarlo dos veces
        if ruta_relativa.startswith('imagenes'):
            # Quitar 'imagenes\' del inicio y usar solo el nombre del archivo
            nombre_archivo = ruta_relativa.replace('imagenes\\', '').replace('imagenes/', '')
            print(f"🔍 DEBUG: Nombre archivo extraído: {nombre_archivo}")
        else:
            nombre_archivo = ruta_relativa
            print(f"🔍 DEBUG: Usando nombre tal como está: {nombre_archivo}")
        
        ruta_completa = os.path.join(directorio_imagenes, nombre_archivo)
        print(f"🔍 DEBUG: Ruta completa construida: {ruta_completa}")
        
        if os.path.exists(ruta_completa):
            print(f"✅ DEBUG: Archivo encontrado!")
            return ruta_completa
        else:
            print(f"❌ DEBUG: Archivo no encontrado en: {ruta_completa}")
            return None
        
    except Exception as e:
        print(f"❌ Error al obtener ruta completa: {e}")
        return None

def limpiar_imagenes_huerfanas():
    """
    Función opcional para limpiar imágenes que no están asociadas a ningún animal.
    Útil para mantenimiento.
    """
    try:
        directorio_imagenes = obtener_ruta_imagenes()
        if not os.path.exists(directorio_imagenes):
            return
            
        # Listar todas las imágenes
        imagenes = [f for f in os.listdir(directorio_imagenes) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp'))]
        
        print(f"Encontradas {len(imagenes)} imágenes en {directorio_imagenes}")
        
        # Aquí podrías implementar lógica para verificar qué imágenes están en uso
        # consultando la base de datos y eliminar las que no están referenciadas
        
    except Exception as e:
        print(f"Error al limpiar imágenes huérfanas: {e}")

# Función de prueba (opcional)
def probar_sistema_imagenes():
    """Función para probar el sistema de imágenes"""
    print("=== Prueba del sistema de imágenes ===")
    print(f"Directorio de imágenes: {obtener_ruta_imagenes()}")
    print(f"Directorio existe: {os.path.exists(obtener_ruta_imagenes())}")
    
    # Crear directorio si no existe
    ruta = obtener_ruta_imagenes()
    if not os.path.exists(ruta):
        os.makedirs(ruta)
        print("Directorio creado")
    
    print("Sistema de imágenes listo para usar")

if __name__ == "__main__":
    # Ejecutar prueba si se ejecuta directamente
    probar_sistema_imagenes()