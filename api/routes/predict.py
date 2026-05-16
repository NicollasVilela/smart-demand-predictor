from fastapi import APIRouter
from pydantic import BaseModel

from api.services.model_service import prever_demanda

router = APIRouter(prefix="/predict", tags=["Predictions"])

class PredictionInput(BaseModel):
    dias: int

@router.post("/")
def predict(payload: PredictionInput):
    resultado = prever_demanda(payload.dias)

    return {
        "dias": payload.dias,
        "previsao": resultado
    }
