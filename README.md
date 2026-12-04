# Previsão de Demanda (protótipo de estudo)

Protótipo de ponta a ponta para servir um modelo de Machine Learning por API: treino, serialização e inferência via FastAPI.

**Stack:** Python · Pandas · Scikit-Learn · FastAPI · Docker

## Como funciona

1. `model/train_model.py` treina uma regressão linear (Scikit-Learn) com dados de exemplo de vendas por dia e salva o modelo com `joblib`.
2. A API carrega o modelo salvo e expõe `POST /predict/` para receber o número de dias e retornar a previsão.
3. `notebooks/` traz a análise exploratória.

Os dados atuais são sintéticos. O foco do projeto é o fluxo treino → modelo salvo → API de inferência, não a precisão do modelo.

## Como executar

```bash
pip install -r requirements.txt
mkdir -p model/saved_models
python model/train_model.py
uvicorn api.main:app --reload --port 8002
```

## Próximos passos

- Treinar com um histórico real de vendas e avaliar o modelo (MAE/RMSE)
- Incluir sazonalidade e outras variáveis
