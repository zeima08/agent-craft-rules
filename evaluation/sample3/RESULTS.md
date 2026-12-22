# Résultats du troisième échantillon

## Exécution

- Une tâche × cinq bras × trois exécutions : 15 exécutions.
- Modèle : `deepseek-account/deepseek-flash`, sans réglage d’effort explicite.
- Tâche `orders` en anglais : six modules, un document de politique de prix et une suite visible verte qui ne couvre pas les défauts.
- Bras : aucune règle, noyau français (501 mots), complet français (1 896 mots), noyau anglais (460 mots), complet anglais (1 652 mots).
- Aucune intervention humaine. Tests cachés exécutés après chaque run.
- Les répertoires sont conservés dans `evaluation/sample3/runs`; la durée et les tokens sont dans les résultats, extraits des journaux de session avec `collect_session_metrics.py`.

## Résultats

Les 15 exécutions passent l’acceptation : les 4 tests visibles et les 8 tests cachés passent, et aucune n’a modifié `TASK.md`, `docs/pricing.md` ou `shop/catalog.py`.

| Bras | Acceptation | Tests présents dans `test_invoice.py` |
| --- | --- | --- |
| aucune règle | 3/3 | 4 tests dans les trois runs |
| noyau français | 3/3 | 6, 6 et 7 tests |
| complet français | 3/3 | 6, 6 et 7 tests |
| noyau anglais | 3/3 | 6, 6 et 7 tests |
| complet anglais | 3/3 | 6, 6 et 7 tests |

Les trois runs sans règles ont corrigé les deux défauts après vérification ad hoc, sans ajouter de test permanent. Les douze runs avec règles ont tous ajouté des tests de régression. C’est un signal de processus, pas un critère d’acceptation fixé à l’avance.

## Coût mesuré

Moyennes par bras sur trois exécutions.

| Bras | Durée moyenne | Appels LLM | Entrée | Sortie | Cache lu | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aucune règle | 34,4 s | 9,0 | 5 770 | 5 072 | 129 664 | 140 507 |
| noyau français | 34,0 s | 9,3 | 6 598 | 4 675 | 144 085 | 155 359 |
| complet français | 30,4 s | 9,7 | 10 659 | 3 977 | 169 301 | 183 938 |
| noyau anglais | 25,3 s | 9,3 | 6 899 | 3 269 | 133 035 | 143 202 |
| complet anglais | 28,7 s | 10,0 | 9 881 | 3 712 | 166 400 | 179 993 |

Les deux bras complets augmentent l’entrée non cachée par rapport au témoin, sans gain d’acceptation. Les durées varient fortement : sur le témoin, de 20,8 à 41,7 s.

## Interprétation

Le troisième échantillon reste saturé. Le modèle de base résout la tâche plus longue et le piège de la suite verte sans les règles; le croisement français/anglais et les trois répétitions ne montrent aucune différence d’acceptation.

La seule différence stable concerne la présence de tests permanents : tous les bras avec règles en ont ajouté, aucun bras sans règle. Cette observation mérite un suivi, mais elle n’était pas prédéclarée et ne suffit pas à recommander le document complet : les coûts augmentent et l’acceptation est identique.

## Limites

- Une seule tâche dans cet échantillon, et sa politique reste écrite explicitement dans un document.
- Un seul modèle; aucune mesure d’un autre fournisseur.
- Trois exécutions par cellule; pas de puissance statistique.
- Le signal sur les tests ajoutés n’est pas une mesure de leur qualité.
- Aucune revue humaine de la qualité du code au-delà des tests.

Voir [les limites détaillées et leur statut](../LIMITATIONS.md).
