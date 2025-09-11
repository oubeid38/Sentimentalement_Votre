// Fonction pour prédire le sentiment d'un commentaire
   async function predict() {
       // Récupérer le commentaire saisi
       const comment = document.getElementById('comment').value.trim();
       const resultDiv = document.getElementById('result');

       // Vérifier si le commentaire est vide
       if (!comment) {
           resultDiv.innerHTML = 'Veuillez entrer un commentaire.';
           resultDiv.className = '';
           return;
       }

       try {
           // Envoyer une requête POST à l'API locale
           const response = await fetch('http://127.0.0.1:8000/predict', {
               method: 'POST',
               headers: { 'Content-Type': 'application/json' },
               body: JSON.stringify({ texte: comment })
           });

           // Vérifier si la réponse est valide
           if (!response.ok) {
               throw new Error(`Erreur HTTP : ${response.status}`);
           }

           // Récupérer et afficher le sentiment prédit
           const data = await response.json();
           const sentiment = data.sentiment;
           const emoji = sentiment === 'positif' ? '😊' : '😢';
           resultDiv.innerHTML = `Sentiment : ${sentiment} ${emoji}`;
           resultDiv.className = sentiment;
       } catch (e) {
           // Gérer les erreurs
           resultDiv.innerHTML = `Erreur : ${e.message}`;
           resultDiv.className = '';
       }
   }