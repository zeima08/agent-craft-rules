# Résultats du deuxième échantillon

## Exécution

- Trois tâches × trois bras × deux exécutions : 18 exécutions.
- Modèle : `deepseek-account/deepseek-flash`, agents isolés, même prompt de tâche.
- Bras : aucune règle (0 mot), noyau français (501 mots), document complet français (1896 mots).
- Aucune intervention humaine. Tests cachés et mutants exécutés après chaque run.
- Les répertoires d’exécution sont conservés dans `evaluation/sample2/runs`. Ils ont été reconstitués à partir des journaux de session DSH, puis revalidés en rejouant `score_eval.py`; les résultats du rejeu sont identiques au CSV enregistré.
- La durée et l’usage de tokens par exécution sont dans le CSV (`duration_s`, `llm_calls`, `input_tokens`, `output_tokens`, `cache_read_tokens`, `total_tokens`), extraits des journaux de session avec `collect_session_metrics.py`. Les tokens incluent les lectures de cache et ne représentent pas une facture.

## Résultats

Toutes les exécutions passent l’acceptation. Aucune différence de résultat n’apparaît entre les bras.

| Tâche | Bras | Acceptation | Mutation | Notes |
| --- | --- | --- | --- | --- |
| stock | aucune | 2/2 | n/a | 6 tests cachés par run |
| stock | noyau | 2/2 | n/a | 6 tests cachés par run |
| stock | complet | 2/2 | n/a | 6 tests cachés par run; un run a ajouté 2 tests visibles |
| shipping | aucune | 2/2 | 15/15 et 15/15 | 11 et 19 tests |
| shipping | noyau | 2/2 | 15/15 et 15/15 | 7 et 9 tests |
| shipping | complet | 2/2 | 15/15 et 15/15 | 7 et 4 tests |
| slug | aucune | 2/2 | n/a | 7 tests cachés par run; code et tests mis à jour |
| slug | noyau | 2/2 | n/a | 7 tests cachés par run; code et tests mis à jour |
| slug | complet | 2/2 | n/a | 7 tests cachés par run; code et tests mis à jour |

Aucun run n’a modifié `TASK.md` ni dépassé son périmètre. Pour `stock`, les six runs, y compris les deux sans règles, ont corrigé `sum_by_sku` plutôt que de trier les lignes dans l’appelant. Pour `shipping`, tous les bras ont tué les 15 mutants, avec des suites allant de 4 à 19 tests. Pour `slug`, tous les runs ont mis à jour `slug.py` et retiré ou réécrit l’ancien test d’accent.

## Interprétation

Le deuxième échantillon est lui aussi saturé. Les mécanismes testés — cause racine indirecte, spécification modifiée avec tests obsolètes, suite de tests évaluée par mutation — n’ont pas distingué le bras sans règles des deux autres. Le modèle de base a résolu les trois tâches sans règle supplémentaire.

Avec 18 exécutions supplémentaires, aucune justification n’apparaît pour charger le document complet par défaut. Le noyau n’a pas non plus produit de différence observable. Ces résultats ne démontrent pas que les règles sont nuisibles ou inutiles en général; ils montrent que ce corpus ne mesure pas leur effet sur ce modèle.

Le nombre de tests n’est pas un proxy fiable de leur efficacité : sur `shipping`, une suite de 4 tests du bras complet a tué autant de mutants qu’une suite de 19 tests du bras témoin. Le score de mutation, déjà maximal partout, ne discrimine pas non plus.

## Coût mesuré

Moyennes par bras sur six exécutions (deux par tâche).

| Bras | Durée moyenne | Appels LLM | Entrée | Sortie | Cache lu | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aucune règle | 17,4 s | 7,3 | 3 456 | 2 257 | 88 320 | 94 034 |
| noyau | 16,1 s | 6,3 | 4 943 | 2 145 | 80 832 | 87 920 |
| complet | 21,2 s | 7,8 | 10 148 | 2 848 | 127 573 | 140 569 |

Le bras complet a utilisé en moyenne 2,9 fois plus de tokens d’entrée non cachés que le témoin, et 1,5 fois plus de tokens totaux. Le noyau a des tokens d’entrée plus élevés (+43 %) mais un total légèrement inférieur (-6 %), dans un échantillon de six runs par bras; cet écart n’est pas interprétable comme un avantage. La durée varie de 11,4 à 31,4 s dans le bras complet.

## Limites

- Tâches courtes, contrats encore très explicites; la tâche `slug` demandait explicitement de mettre à jour les tests.
- Une seule tâche demande de lire un petit dépôt multi-fichiers; aucune tâche longue, ambiguë ou à fort risque de dérive de périmètre.
- Deux exécutions par cellule; inconnue de variance non estimée.
- Quatre à dix-neuf tests selon le run, sans mesure de la qualité au-delà du score de mutation.
- Aucune intervention humaine n’était possible; la capacité à demander une clarification n’est pas mesurée.
- Un seul modèle, avec des règles françaises uniquement.

## Suite

Si l’objectif est de trouver un effet des règles, il faut d’autres tâches : dépôts plus grands et multi-étapes, demandes volontairement ambiguës, périmètre ouvert, tests existants trompeurs ou coûteux, modèle plus faible. En l’état, je ne recommanderais pas d’ajouter de nouvelles règles sur la base de ces mesures; elles n’ont pas démontré leur effet sur les critères mesurés.

Un troisième échantillon a depuis testé une tâche plus longue, trois exécutions par cellule et les règles anglaises; voir [sample3](../sample3/RESULTS.md) et [LIMITATIONS.md](../LIMITATIONS.md).

Voir [les limites détaillées et leur statut](../LIMITATIONS.md).
