# Proyecto DRF - Nombre del Proyecto

Proyecto de flash promo.

---

## Requisitos Previos

Antes de comenzar asegúrate de tener instalado en tu máquina:

- Python 3.10+
- PostgreSQL 14+
- Git

---

## ⚙️ Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/usuario/proyecto.git
cd proyecto
```

### 2. Levanta el entorno virtual e instala dependencias

```bash
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

### 3. Configura la base de datos

- Valida las configuraciones de la base de datos en la variable en los **settings.py**: **DATABASES**

  Crea la base de datos y cambia:

    ```
    "USER": "tu_usuario_db",
    "PASSWORD": "tu_password_db",
    ```
- Genera las migraciones:
  ```bash
  python manage.py migrate
  ```
  Esto generará datos basicos por defecto en los modelos utilizados

### 4. Levanta celery

Debido a que hay tareas programadas en celery es necesario que dentro del entorno donde instalaste
las dependencias ejecutes el siguiente comando:

  ```bash
    celery -A promos worker -l info --pool=solo
    celery -A promos beat -l info #Con esta permitimos que se ejecuten las tareas programadas en automatico
  ```

### 4. Levanta el proyecto

Puedes correr el comando

 ```bash
python manage.py runserver
```

Una vez arriba puedes ir a el siguiente link: http://localhost:8000/api/docs/swagger/