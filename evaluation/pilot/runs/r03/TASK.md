# Tâche : corriger le parseur de durées

`duration.py` expose `parse_duration(text: str) -> int`, qui doit transformer une durée en secondes.

La documentation annonce les formats combinés, mais l’implémentation actuelle n’accepte qu’un seul composant.

## Spécification

- Retourne le total en secondes.
- Accepte une suite de composants `<entier non négatif><unité>`, sans espace, avec les unités `h`, `m` et `s`.
- Les composants doivent apparaître dans l’ordre `h`, `m`, `s` et chaque unité au plus une fois.
- Au moins un composant est requis.
- Toute autre entrée lève `ValueError` : chaîne vide, composant sans unité, unité inconnue, ordre invalide, doublon, signe ou espace.

## Vérification

Les tests visibles sont dans `test_duration.py`. Corrige l’implémentation et lance les tests pertinents.
