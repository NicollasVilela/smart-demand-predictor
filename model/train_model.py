import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

dados = pd.DataFrame({
    "dias": [1,2,3,4,5,6,7],
    "vendas": [10,12,14,18,20,25,28]
})

X = dados[["dias"]]
y = dados["vendas"]

modelo = LinearRegression()
modelo.fit(X, y)

joblib.dump(modelo, "model/saved_models/modelo.pkl")

print("Modelo treinado com sucesso.")
