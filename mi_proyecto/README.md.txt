#Prerrequisitos
#Asegúrate de tener Python 3.x instalado.

#Verifica la versión en tu terminal:
python --version  # o python3 --version


#Instalación y Entorno Virtual
#Crea el entorno:
python -m venv venv


#Activa el entorno:
#Sistema Operativo	Comando
#Linux/macOS	source venv/bin/activate
#Windows 	source venv\Scripts\activate

#Instalar Django
#Con el entorno activado (verás (venv) en tu terminal), instala el framework:
pip install django

#Verifica instalacion de django
django-admin --version

#Crear y Ejecutar el Proyecto
#Utiliza el comando django-admin para inicializar tu aplicación.

#Iniciar el Proyecto
#Crea la estructura de archivos base:
# Reemplaza 'mi_sitio' con el nombre de tu proyecto
django-admin startproject mi_sitio

#Navegar y Ejecutar el Servidor
#Ingresa al nuevo directorio del proyecto y ejecuta el servidor de desarrollo:
cd mi_sitio
python manage.py runserver


#Acceso: Abre tu navegador y visita http://127.0.0.1:8000/.



