TP Détection de Sentiment
Ce projet implémente une API pour analyser le sentiment de commentaires de films (positif/négatif) à l’aide d’un modèle entraîné sur le dataset IMDb.
Prérequis

Python 3.8+
Docker (facultatif, pour la dockerisation)
Git

Installation

Clonez le dépôt :
git clone https://github.com/TON_UTILISATEUR/sentiment-tp.git
cd sentiment-tp


Créez et activez un environnement virtuel :
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows


Installez les dépendances :
pip install -r requirements.txt


Téléchargez le dataset IMDb :

Téléchargez aclImdb_v1.tar.gz depuis http://ai.stanford.edu/~amaas/data/sentiment/.
Décompressez dans le dossier sentiment-tp/ pour obtenir aclImdb/train/pos, aclImdb/train/neg, etc.


Entraînez le modèle :
python train_model.py

Cela génère pipeline_sentiment.joblib.


Lancer l’API

Lancez l’API FastAPI :uvicorn sentiment_api:app --reload


Ouvrez http://127.0.0.1:8000/docs pour tester l’endpoint /predict.

Dockerisation

Construisez l’image :docker build -t sentiment-api .


Lancez le conteneur :docker run -p 8000:8000 sentiment-api



Déploiement

Déployez l’API sur Render (Web Service, runtime Docker).
Déployez un front-end (si index.html existe) comme Static Site sur Render.
