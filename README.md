# Recherche documentaire locale · Maintenance biomédicale

Comment retrouver une procédure quand la question contient une faute de frappe ? Ce projet compare deux méthodes TF-IDF sur six fiches fictives en français. Il illustre l’étape de recherche documentaire d’un système RAG. Il ne génère aucune recommandation médicale.

## Essai rapide

Avec Python 3.12 dans un environnement virtuel, exécuter les commandes suivantes.

```sh
python -m pip install -r requirements.txt
python search.py "Où archivr le raport ?"
python evaluate.py
python -m unittest
```

La recherche renvoie le texte exact de la fiche, son identifiant et un score de similarité cosinus. Le service s’abstient si le score est inférieur à 0,20 ou si les deux meilleurs scores diffèrent de moins de 0,06. Les calculs restent sur la machine.

## Résultats de démonstration

| Représentation | Réponses ou abstentions attendues |
| --- | ---: |
| Mots entiers | 7 sur 14 |
| Fragments de 3 à 5 caractères | 14 sur 14 |

Les [14 exemples](results.json) ont été écrits pour ce [petit corpus](corpus.json). Ils comprennent quatre requêtes avec des fautes et quatre cas où la recherche doit s’abstenir. Le score indique le comportement sur ces exemples de développement. Une évaluation indépendante nécessiterait de nouvelles questions, d’autres documents et une analyse des confusions entre procédures proches.

Exercice développé avec assistance IA. N’y introduire aucun document confidentiel ou dossier médical.
