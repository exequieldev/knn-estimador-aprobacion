from sklearn.neighbors import KNeighborsClassifier

# Datos de entrenamiento
X = [[1], [2], [3], [4], [5], [6]]
y = [0, 0, 0, 1, 1, 1]

modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X, y)

horas = float(input("Ingrese horas de estudio: "))
prediccion = modelo.predict([[horas]])
print("Resultado:", "Aprobado" if prediccion[0] == 1 else "Reprobado")
