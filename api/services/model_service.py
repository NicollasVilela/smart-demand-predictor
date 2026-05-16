import joblib
import pandas as pd

modelo = joblib.load("model/saved_models/modelo.pkl")

def prever_demanda(dias: int):
    entrada = pd.DataFrame({
        "dias": [dias]
    })

    resultado = modelo.predict(entrada)

    return round(float(resultado[0]), 2)
