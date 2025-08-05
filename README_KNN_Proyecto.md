
# Clasificación de Estudiantes con K-Nearest Neighbors (KNN)

Este proyecto utiliza un modelo de inteligencia artificial supervisada, específicamente el algoritmo **K-Nearest Neighbors (KNN)**, para predecir si un estudiante aprobará o no en función de las horas de estudio.

## ¿Qué es `KNeighborsClassifier`?

`KNeighborsClassifier` es una clase proporcionada por la librería `scikit-learn` (`sklearn`) que implementa el algoritmo KNN. Es un algoritmo supervisado que clasifica un nuevo dato basándose en la mayoría de las clases de sus vecinos más cercanos.

```python
from sklearn.neighbors import KNeighborsClassifier
```

### Entrenamiento del modelo

```python
X = [[1], [2], [3], [4], [5], [6]]  # Horas de estudio
y = [0, 0, 0, 1, 1, 1]              # 0: Reprobado, 1: Aprobado

modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X, y)
```

### Predicción

```python
horas = float(input("Ingrese horas de estudio: "))
prediccion = modelo.predict([[horas]])
print("Resultado:", "Aprobado" if prediccion[0] == 1 else "Reprobado")
```

## Inteligencia Artificial Supervisada

Este proyecto pertenece al tipo de **IA Supervisada**, en la cual el modelo aprende a partir de datos etiquetados, es decir, se le indican los resultados esperados durante el entrenamiento.

---

## Instalación de Python

1. Ir a la página oficial: https://www.python.org/
2. Descargar la última versión estable para tu sistema operativo.
3. Durante la instalación, asegurarse de **marcar la opción "Add Python to PATH"**.
4. Confirmar la instalación ejecutando en terminal:

```bash
python --version
```

---

## Instalación de Docker

1. Ir a la página oficial: https://www.docker.com/products/docker-desktop/
2. Descargar e instalar Docker Desktop.
3. Verificar que Docker esté instalado ejecutando:

```bash
docker --version
```

---

## Pasos para construir y ejecutar el proyecto

### 1. Crear el archivo Python

Guardar el siguiente código en un archivo llamado `modelo.py`:

```python
from sklearn.neighbors import KNeighborsClassifier

X = [[1], [2], [3], [4], [5], [6]]
y = [0, 0, 0, 1, 1, 1]

modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X, y)

horas = float(input("Ingrese horas de estudio: "))
prediccion = modelo.predict([[horas]])
print("Resultado:", "Aprobado" if prediccion[0] == 1 else "Reprobado")
```

### 2. Crear un archivo `requirements.txt`

```text
scikit-learn
```

### 3. Crear un archivo `Dockerfile`

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "modelo.py"]
```

### 4. Construir la imagen de Docker

Desde la terminal, navegar a la carpeta del proyecto y ejecutar:

```bash
docker build -t mi-python-app .
```

### 5. Ejecutar el contenedor

```bash
docker run -it mi-python-app
```

> El parámetro `-it` permite la entrada por teclado (input) en el contenedor.

---

¡Listo! Ahora tendrás una pequeña IA que predice si un estudiante aprobará o no dependiendo de las horas que estudia.
