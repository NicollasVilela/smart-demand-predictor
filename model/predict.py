import joblib
import pandas as pd

modelo = joblib.load("model/saved_models/modelo.pkl")

entrada = pd.DataFrame({
    "dias": [10]
})

previsao = modelo.predict(entrada)

print(f"Previsão de vendas: {previsao[0]:.2f}")
