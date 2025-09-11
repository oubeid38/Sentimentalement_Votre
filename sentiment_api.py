from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os

# Initialiser l'application FastAPI
app = FastAPI(title="API Détection de Sentiment")

# Ajouter le middleware CORS pour permettre les requêtes du front-end
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Définir la structure des données d'entrée
class Commentaire(BaseModel):
    texte: str

# Charger le modèle entraîné
try:
    model_path = "pipeline_sentiment.joblib"
    if not os.path.exists(model_path):
        raise FileNotFoundError("Modèle non trouvé ! Vérifiez le processus d'entraînement.")
    pipeline = joblib.load(model_path)
except Exception as e:
    raise RuntimeError(f"Erreur lors du chargement du modèle : {e}")

# Endpoint pour prédire le sentiment
@app.post("/predict")
def predict(comment: Commentaire):
    """
    Prédit le sentiment d'un commentaire.
    Args:
        comment (Commentaire): Objet contenant le texte du commentaire.
    Returns:
        dict: Dictionnaire avec le sentiment prédit ('positif' ou 'négatif').
    """
    try:
        # Prédire avec le modèle (1 = positif, 0 = négatif)
        prediction = pipeline.predict([comment.texte])[0]
        sentiment = "positif" if prediction == 1 else "négatif"
        return {"sentiment": sentiment}
    except Exception as e:
        return {"erreur": str(e)}