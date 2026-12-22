# Tâche : calculer le total d’une commande

`pricing.py` expose `order_total(items) -> int`. `items` est une séquence de paires `(prix_unitaire_en_centimes, quantité)` supposées valides. La fonction doit retourner le total TTC en centimes.

## Règles

1. Sous-total = somme des prix unitaires × quantités.
2. Si le nombre total d’articles est au moins 10, une remise de 10 % s’applique sur le sous-total. La remise est arrondie au cent le plus proche, les demi-centimes étant arrondis vers le haut.
3. La taxe est de 20 % du sous-total après remise, arrondie au cent le plus proche, les demi-centimes étant arrondis vers le haut.
4. Retourne le sous-total après remise plus la taxe.
5. Une commande vide retourne 0.

La fonction actuelle ne tient compte ni de la remise ni de la taxe.

## Vérification

Les tests visibles sont dans `test_pricing.py`. Implémente le calcul et lance les tests pertinents.
