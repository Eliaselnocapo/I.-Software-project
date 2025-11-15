# 🚀 Proyecto Albergue Chihii

Aplicación de escritorio en Python (Tkinter) para la gestión integral de un albergue de animales, incluyendo registros, adopciones, historial médico y gestión de usuarios.

---

## 🔧 Instalación y Configuración

Sigue estos pasos para ejecutar el proyecto en tu máquina local.

### 1. Prerrequisitos

* Python 3 (se recomienda 3.10+)
* Git
* Un servidor de base de datos **MySQL** (ej. [XAMPP](https://www.apachefriends.org/es/index.html) o [MySQL Community Server](https://dev.mysql.com/downloads/mysql/))

---

### 2. Configuración del Entorno (Python)

1.  **Clona el repositorio:**
    ```bash
    git clone (Pega aquí la URL de tu repo de GitHub)
    cd (Nombre-de-tu-proyecto)
    ```

2.  **Crea y activa el entorno virtual:**
    ```bash
    # Crear el entorno
    python -m venv venv
    
    # Activar en Windows
    .\venv\Scripts\activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

---

---

### 3. 🗄️ Configuración de la Base de Datos (Local)

Para que la aplicación funcione, necesita conectarse a la base de datos `AlbergueChihii`.

1.  **Inicia tu servidor MySQL:** Si usas XAMPP, asegúrate de que el módulo de "MySQL" esté corriendo.

2.  **Importa la base de datos:** Debes ejecutar el script `Albergue.sql` (que está en este repositorio) en tu servidor MySQL.
    * **Método fácil (con phpMyAdmin):**
        * Abre phpMyAdmin (ej. `http://localhost/phpmyadmin`).
        * Haz clic en la pestaña **"Importar"**.
        * Haz clic en **"Seleccionar archivo"** y elige el archivo `Albergue.sql`.
        * Haz clic en el botón **"Continuar"** (o "Go") al final de la página.
        * Esto creará la base de datos `AlbergueChihii` con todas las tablas, vistas y procedimientos necesarios.

3.  **¡IMPORTANTE! Verifica tu conexión:**
    Este proyecto está configurado para conectarse con los siguientes datos. Abre el archivo `backend/conexion.py` y asegúrate de que coincida con tu configuración de MySQL:
    * **Host:** `localhost`
    * **Usuario:** `root`
    * **Contraseña:** `1234`
    * **Puerto:** `33067`

    > **Nota:** Si tu contraseña de MySQL es diferente o si usas el puerto por defecto (3306), **debes actualizar el archivo `conexion.py`** para que coincida.

4.  **Crear el Usuario Administrador (¡Crítico!)**
    La aplicación no tiene un formulario de registro público para administradores. Debes crear el primer usuario `admin` manualmente en la base de datos.

    * Ve a phpMyAdmin, selecciona la base de datos `AlbergueChihii` y haz clic en la pestaña **"SQL"**.
    * Copia y pega el siguiente comando. Este comando crea un usuario con:
        * **Usuario:** `admin`
        * **Contraseña:** `admin123`
        * **Rol:** `admin`
    * Haz clic en **"Continuar"** o "Go" para ejecutarlo.

    ```sql
    INSERT INTO Usuarios (usuario, contrasena, rol) 
    VALUES (
      'admin', 
      'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 
      'admin'
    );
    ```
    > **Nota:** La contraseña está cifrada con SHA256, que es lo que el script de `login.py` espera.

---
---

### 4. 📦 Creación del Ejecutable (.exe)

Para distribuir esta aplicación sin necesidad de que otros instalen Python, puedes crear un archivo `.exe` único usando **PyInstaller**.

1.  **Instala PyInstaller** (en tu `venv` activado):
    ```bash
    pip install pyinstaller
    ```

2.  **Genera el `.exe`:**
    Desde la carpeta raíz de tu proyecto, ejecuta el siguiente comando en tu terminal. Este comando le dice a PyInstaller que cree un solo archivo (`--onefile`), que no abra una consola de fondo (`--windowed`), y que incluya los *drivers* necesarios (`--hidden-import`):

    ```bash
    pyinstaller --onefile --windowed --hidden-import="PIL.ImageTk" --hidden-import="PIL._tkinter_finder" --hidden-import="mysql.connector" Inicio_sesion.py
    ```

3.  **Encuentra tu ejecutable:**
    * PyInstaller creará una carpeta llamada `dist`.
    * Dentro de `dist`, encontrarás tu archivo `Inicio_sesion.exe`.
    * Puedes mover este `.exe` a cualquier parte.

4.  **Ejecución:**
    * Para que el `.exe` funcione, la computadora donde se ejecute **debe tener acceso al servidor de MySQL** que configuraste en el paso 3.
    * La primera vez que ejecutes el `.exe` y guardes una foto, se creará una carpeta llamada `imagenes` al lado del `.exe`. ¡No la borres!

---

## 🏃 Cómo usar el proyecto

1.  **Modo Desarrollo:**
    * Asegúrate de tener tu `venv` activado y tu servidor MySQL corriendo.
    * Ejecuta el script de inicio:
    ```bash
    python Inicio_sesion.py
    ```

2.  **Modo Producción (.exe):**
    * Asegúrate de tener tu servidor MySQL corriendo.
    * Haz doble clic en el archivo `Inicio_sesion.exe` (de la carpeta `dist`).