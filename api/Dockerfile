
# Imagen base de Python
FROM python:3.12-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Crear un usuario sin privilegios de administrador
RUN useradd --create-home appuser

# Copiar e instalar las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la API
COPY src/ ./src/

# Ejecutar con un usuario sin privilegios
USER appuser

# Puerto interno de la API
EXPOSE 5000

# Iniciar la aplicación
CMD ["python", "src/app.py"]
