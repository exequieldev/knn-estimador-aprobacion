FROM python:3.11-slim

# Instala Git
RUN apt-get update && apt-get install -y git

# Crea y usa una carpeta dentro del contenedor
WORKDIR /app

# Copia los archivos del proyecto al contenedor
COPY . /app

# Instala scikit-learn
RUN pip install --no-cache-dir -r requirements.txt

# Ejecutar proyecto python
CMD ["python", "modelo.py"]
