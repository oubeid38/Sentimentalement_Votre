import pandas as pd
import os
import joblib
import urllib.request
import tarfile
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

# Fonction pour télécharger et extraire le dataset IMDb si absent
def download_and_extract_imdb():
    """
    Télécharge et extrait le dataset IMDb depuis l'URL officielle si le dossier aclImdb n'existe pas.
    """
    if not os.path.exists('aclImdb'):
        print("Téléchargement du dataset IMDb...")
        url = "http://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz"
        urllib.request.urlretrieve(url, "aclImdb_v1.tar.gz")
        print("Extraction du dataset...")
        with tarfile.open("aclImdb_v1.tar.gz", "r:gz") as tar:
            tar.extractall()
        print("Dataset extrait avec succès.")

# Fonction pour charger les données depuis un dossier (train ou test)
def prepare_data(path):
    """
    Charge les commentaires et leurs étiquettes depuis le dossier spécifié.
    Args:
        path (str): Chemin vers le dossier contenant 'pos' et 'neg' (ex: 'aclImdb/train').
    Returns:
        pd.DataFrame: DataFrame avec colonnes 'review' (texte) et 'label' (1=positif, 0=négatif).
    """
    reviews = []
    labels = []
    for sentiment in ['pos', 'neg']:
        sentiment_dir = os.path.join(path, sentiment)
        for file_name in os.listdir(sentiment_dir):
            file_path = os.path.join(sentiment_dir, file_name)
            with open(file_path, 'r', encoding='UTF-8') as file:
                review = file.read()
                reviews.append(review)
                # Étiquette : 1 pour positif (pos), 0 pour négatif (neg)
                labels.append(1 if sentiment == 'pos' else 0)
    df = pd.DataFrame({"review": reviews, "label": labels})
    print(f"Chargement des données depuis {path}:")
    print(df.head(), df.shape)
    return df

# Télécharger le dataset si nécessaire
download_and_extract_imdb()

# Charger les données d'entraînement et de test
df_train = prepare_data("aclImdb/train")
df_test = prepare_data("aclImdb/test")

# Séparer les features (textes) et les labels
X_train = df_train['review']
y_train = df_train['label']
X_test = df_test['review']
y_test = df_test['label']

# Créer un pipeline avec vectorisation TF-IDF et régression logistique
pipeline = Pipeline([
    ('vect', TfidfVectorizer(max_features=5000, stop_words="english")),
    ('clr', LogisticRegression())
])
# - 'vect' : Convertit les textes en matrice TF-IDF (limité à 5000 mots, sans mots courants en anglais)
# - 'clr' : Modèle de régression logistique pour la classification binaire

# Entraîner le pipeline sur les données d'entraînement
pipeline.fit(X_train, y_train)

# Évaluer les performances sur les données de test
y_pred = pipeline.predict(X_test)
print("Rapport de classification :")
print(classification_report(y_test, y_pred))
print("Matrice de confusion :")
print(confusion_matrix(y_test, y_pred))

# Sauvegarder le modèle entraîné
joblib.dump(pipeline, "pipeline_sentiment.joblib")
print("Modèle sauvegardé dans pipeline_sentiment.joblib")