import os
import sys
import webbrowser
import traceback
from threading import Timer

if __name__ == "__main__":
    try:
        # Si corre como ejecutable de PyInstaller, usamos la ruta temporal de extracción
        if getattr(sys, 'frozen', False):
            current_dir = sys._MEIPASS
        else:
            current_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Inyectamos la ruta al principio para que Python encuentre 'configuration' y 'pages'
        if current_dir not in sys.path:
            sys.path.insert(0, current_dir)
        # ----------------------------------

        # Establecemos el entorno de Django apuntando a tu carpeta 'configuration'
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
        
        # Inicializamos Django de forma segura
        import django
        django.setup()

        # Importamos las herramientas de Django una vez que el entorno está listo
        from django.core.management import execute_from_command_line

        # Función para abrir el navegador de forma automática
        def open_browser():
            webbrowser.open_new("http://127.0.0.1:8000/")

        # Lanzamos el temporizador de 2 segundos para abrir la web
        Timer(2, open_browser).start()
        
        # Arrancamos el servidor local
        execute_from_command_line(["manage.py", "runserver", "127.0.0.1:8000", "--noreload"])
        
    except Exception as e:
        # Si algo vuelve a fallar, este bloque creará un archivo de texto con el error exacto
        with open("error_log.txt", "w", encoding="utf-8") as f:
            f.write("HA OCURRIDO UN ERROR CRÍTICO AL INICIAR LA APLICACIÓN:\n\n")
            traceback.print_exc(file=f)