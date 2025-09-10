import pandas as pd
import os
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer


def prepare_data(path):
    reviews = []
    labels = []
    for sentiment in ['pos', 'neg']:
        sentiment_dir = os.path.join(path, sentiment)
        for file_name in os.listdir(sentiment_dir):
            file_path = os.path.join(sentiment_dir, file_name)
            with open(file_path, 'r', encoding='UTF-8') as file:
                review = file.read()
                reviews.append(review)
                """if sentiment== 'pos':
                    labels.append(1)
                else:
                    labels.append(0) """
                
                labels.append(1 if sentiment == 'pos' else 0)
    df = pd.DataFrame({"review": reviews, "label": labels})
    print(df.head(), df.shape)
    return df

df_train = prepare_data("aclImdb/train")
df_test = prepare_data("aclImdb/test")

X_train = df_train['review']
y_train = df_train['label']
X_test = df_test['review']
y_test = df_test['label']

pipeline = Pipeline([
    ('vect', TfidfVectorizer(max_features=5000, stop_words="english")),
    ('clr', LogisticRegression())
])

pipeline.fit(X_train, y_train)

""" vectorizer = TfidfVectorizer(max_features=5000, stop_words="english")
X_train_vectorise = vectorizer.fit_transform(X_train)
print(X_train_vectorise)  """

y_pred = pipeline.predict(X_test)
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

""" X_test_vectorise = vectorizer.transform(X_test) """

joblib.dump(pipeline, "pipeline_sentiment.joblib")
