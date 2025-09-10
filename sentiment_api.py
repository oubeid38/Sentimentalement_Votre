from fastapi import FastAPI
from pydantic import BaseModel

import joblib
import os

# Créer l'application FastAPI
app = FastAPI(title="Sentiment API")

# Définir le format de l'entrée 
class Commentaire(BaseModel):
    texte: str

pipeline = joblib.load("pipeline_sentiment.joblib")

@app.post("/predict")
def predict(comment: Commentaire):
    prediction = pipeline.predict([comment.texte])[0]
    return {"sentiment": "positif" if prediction == 1 else "négatif"}
