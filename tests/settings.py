SECRET_KEY = "solo-para-pruebas"
DEBUG = False
INSTALLED_APPS = ["django.contrib.contenttypes", "abitech_antibot"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
USE_TZ = True
LANGUAGE_CODE = "es"
ANTIBOT = {"SECRET": "secreto-de-prueba"}
