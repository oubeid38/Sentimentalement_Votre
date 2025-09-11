# Utiliser une image Python légère
FROM python:3.10-slim

# Installer tar pour extraire le dataset IMDb
RUN apt-get update && apt-get install -y tar && rm -rf /var/lib/apt/lists/*

# Définir le répertoire de travail
WORKDIR /app

# Copier et installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier les scripts Python
COPY train_model.py .
COPY sentiment_api.py .

# Générer le modèle en exécutant train_model.py
RUN python train_model.py

# Lancer l'API FastAPI avec Uvicorn
CMD ["uvicorn", "sentiment_api:app", "--host", "0.0.0.0", "--port", "8000"]