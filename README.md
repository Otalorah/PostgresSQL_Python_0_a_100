## Instrucciones de instalación y ejecución

1. **Clonar el repositorio (opcional)**
   Si tienes Git instalado, puedes clonar este repositorio ejecutando el siguiente comando en tu terminal:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   ```
   Si no tienes Git, simplemente descarga el proyecto como un archivo ZIP y extrae su contenido.

2. **Crear un entorno virtual**
   Es recomendable usar un entorno virtual para aislar las dependencias del proyecto. Para crear y activar un entorno virtual, sigue estos pasos:

   En Windows:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   En macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar las dependencias**
   Una vez que el entorno virtual esté activado, instala las dependencias necesarias ejecutando:
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar el proyecto**
   Para ejecutar el proyecto, utiliza el archivo `main.py` como punto de entrada. En la terminal, ejecuta:
   ```bash
   python main.py
   ```

## Archivos principales

- `main.py`: Archivo principal para ejecutar el proyecto.
- `database.py`: Contiene funciones relacionadas con la base de datos.
- `schemas.py`: Define las tablas utilizadas en el proyecto.
- `requirements.txt`: Lista de dependencias necesarias para el proyecto.

## Notas adicionales

- Si encuentras algún problema, asegúrate de que todas las dependencias estén instaladas correctamente y que el entorno virtual esté activado.
- Si necesitas ayuda adicional, no dudes en contactar al instructor del curso o consultar la documentación oficial de Python.
