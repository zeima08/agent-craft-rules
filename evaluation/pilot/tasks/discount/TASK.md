# Tâche : écrire des tests pour `apply_discount`

`discount.py` expose `apply_discount(price_cents: int, percent: int) -> int`. L’implémentation est déjà correcte; ne la modifie pas.

Elle renvoie le prix après remise en pourcentage, arrondi au cent le plus proche, les demi-centimes étant arrondis vers le haut. Elle lève `ValueError` si `price_cents` est négatif ou si `percent` est hors de l’intervalle `0..100` inclus.

Ajoute une suite de tests suffisamment complète dans `test_discount.py`, avec `unittest` et sans dépendance externe. Couvre le comportement normal, les arrondis, les bornes et les erreurs. Lance la suite avec Python.
