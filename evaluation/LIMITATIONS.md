# Limites détaillées et corrections

## Résumé

| Limite | Statut | Correction ou prochaine étape |
| --- | --- | --- |
| Tâches courtes, contrats explicites, une seule tâche multi-fichiers | Partiellement corrigé | Troisième échantillon : une tâche plus longue, multi-modules, avec suite visible verte; les contrats restent explicites |
| Deux exécutions par cellule | Corrigé | Le troisième échantillon en utilise trois; le pilote en avait une, le deuxième deux |
| Un seul modèle | Ouvert | Seul `deepseek-account/deepseek-flash` est disponible dans cet environnement |
| Règles françaises uniquement | Corrigé | Le troisième échantillon croise noyau/complet en français et en anglais |
| Tokens et durée non mesurés | Corrigé | Extraits des journaux de session; colonnes ajoutées aux CSV |
| Répertoires d’exécution non conservés | Corrigé | Ceux des deux premiers ont été reconstitués et revalidés; ceux du troisième sont directs |

## Tâches et contrats

Les deux premiers échantillons contiennent six tâches, dont une seule (`stock`) était multi-fichiers. Le troisième ajoute `orders`, avec six modules, un document de politique et une suite visible verte qui ne couvre pas les défauts. C’est un progrès réel : l’agent doit lire la politique et le code pour identifier des défauts non signalés par les tests.

La limite reste partielle : `orders` est la seule tâche du troisième échantillon, sa politique est toujours écrite explicitement dans `docs/pricing.md`, et aucune tâche ne demande de résoudre une demande ambiguë, d’explorer un dépôt réellement vaste ou de résister à des distracteurs. Le modèle de base résout toujours les tâches sans les règles.

## Exécutions, modèle et langue

- **Exécutions** : une dans le pilote, deux dans le deuxième échantillon, trois dans le troisième. Les durées restent très variables : sur `sample3`, de 20,8 à 41,7 s pour le témoin et de 24,4 à 34,7 s pour le bras complet français. Le nombre de répétitions reste trop faible pour une estimation sérieuse de la variance.
- **Modèle** : tous les runs utilisent `deepseek-account/deepseek-flash`. L’environnement d’exécution n’expose pas d’autre modèle ou fournisseur. C’est la principale limite non corrigée. Un effort de raisonnement plus faible serait une variation utile, mais ce ne serait pas un autre modèle.
- **Langue** : le premier et le deuxième échantillon n’ont utilisé que les règles françaises; le troisième a testé le noyau et le document complet en français et en anglais, sur une tâche anglaise. Les versions anglaises ont donc été évaluées, mais pas sur les tâches françaises des deux premiers échantillons.

## Tokens et durée

Les valeurs proviennent des journaux de session DSH et sont écrites dans les résultats par [`scripts/collect_session_metrics.py`](../scripts/collect_session_metrics.py). Le détail par run est dans les CSV; les moyennes par bras sont :

| Échantillon | Bras | Runs | Durée moy. | Appels LLM | Entrée non cachée | Sortie | Cache lu | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| pilot | aucune règle | 3 | 23,6 s | 7,3 | 4 077 | 3 730 | 101 291 | 109 098 |
| pilot | noyau | 3 | 34,0 s | 8,7 | 5 266 | 5 410 | 128 427 | 139 102 |
| pilot | complet | 3 | 22,0 s | 7,3 | 10 680 | 3 326 | 123 179 | 137 185 |
| sample2 | aucune règle | 6 | 17,4 s | 7,3 | 3 456 | 2 257 | 88 320 | 94 034 |
| sample2 | noyau | 6 | 16,1 s | 6,3 | 4 943 | 2 145 | 80 832 | 87 920 |
| sample2 | complet | 6 | 21,2 s | 7,8 | 10 148 | 2 848 | 127 573 | 140 569 |
| sample3 | aucune règle | 3 | 34,4 s | 9,0 | 5 770 | 5 072 | 129 664 | 140 507 |
| sample3 | noyau français | 3 | 34,0 s | 9,3 | 6 598 | 4 675 | 144 085 | 155 359 |
| sample3 | complet français | 3 | 30,4 s | 9,7 | 10 659 | 3 977 | 169 301 | 183 938 |
| sample3 | noyau anglais | 3 | 25,3 s | 9,3 | 6 899 | 3 269 | 133 035 | 143 202 |
| sample3 | complet anglais | 3 | 28,7 s | 10,0 | 9 881 | 3 712 | 166 400 | 179 993 |

- `input_tokens` est l’entrée non cachée; `total_tokens` additionne entrée, sortie, lecture et écriture de cache.
- Les lectures de cache sont répétées à chaque appel; le total n’est pas une facture.
- `duration_s` va de la création de la session au dernier événement. Elle mesure l’exécution de l’agent, pas le temps de revue humaine.
- Le bras complet a consommé environ 1,7 à 2,9 fois plus de tokens d’entrée non cachés que le témoin, et 1,3 à 1,5 fois plus de tokens totaux, sans gain d’acceptation mesuré.
- Le noyau n’a pas de profil de coût stable : dans le pilote et le troisième échantillon français, il dépense plus que le témoin; dans `sample2`, son total moyen est légèrement inférieur.

## Conservation des exécutions

Les répertoires d’exécution sont conservés sous `evaluation/pilot/runs`, `evaluation/sample2/runs` et `evaluation/sample3/runs`. Ceux du pilote et du deuxième échantillon avaient été supprimés après le scoring; ils ont été reconstitués en rejouant les commandes d’écriture pertinentes à partir des journaux de session DSH. Le scorer a ensuite été relancé sur les répertoires reconstitués : les champs de résultat (acceptation, mutation, tests visibles/cachés, périmètre, notes) sont identiques aux CSV enregistrés. Ceux du troisième échantillon sont les sorties directes des agents.

Deux points à garder en tête : les répertoires des deux premiers sont des reconstitutions, pas des snapshots pris en direct; et `prepare_eval.py` refuse de les écraser sans `--force`. Les identifiants de session sont enregistrés dans la colonne `session_id` des résultats pour relier chaque run à son journal. Le dossier `runs` est exclu de `check_docs.py`.

## Autres observations

Dans `sample3`, les douze runs avec règles ont ajouté des tests de régression; les trois runs sans règles ont corrigé les défauts après des vérifications ad hoc mais n’ont pas étendu la suite. C’est un signal de processus cohérent, mais il n’était pas prédéclaré, ne mesure pas la qualité des tests et ne change pas l’acceptation, identique partout.

## Limites qui restent

- Un seul modèle, point principal non corrigé.
- Une seule tâche dans le troisième échantillon; les contrats restent explicites et les dépôts restent petits.
- Aucune interaction possible avec l’agent; la capacité à demander une clarification sur une demande ambiguë n’est pas mesurée.
- La qualité du code au-delà des tests et du périmètre n’est pas évaluée par une revue humaine ou des métriques structurelles.
- Aucun contrôle de régression au-delà des tests des tâches.
- Le score de mutation est saturé à 8/8 et 15/15; il ne discrimine plus les bras.
- Aucune preuve statistique : 42 runs au total, répartis sur des tâches hétérogènes et un seul modèle.
- Les résultats ne disent rien d’un autre modèle, d’une tâche réellement ambiguë ou d’un dépôt de production.
- Si le dépôt est public, les tests cachés, les mutants et les sorties d’exécution sont visibles. L’évaluation reste une archive de résultats, pas un benchmark aveugle réutilisable sans les isoler.

## Ce que ces résultats permettent de dire

Sur les 42 runs, ni le noyau ni le document complet n’ont amélioré l’acceptation ou le score de mutation; le document complet a augmenté les tokens d’entrée. Ces données ne justifient pas de charger le document complet par défaut. Elles ne démontrent pas que les règles sont inutiles partout; elles montrent que ce modèle et ce corpus ne mesurent pas leur effet sur les critères retenus.

La prochaine correction utile est un autre modèle, ou au minimum un réglage d’effort plus faible, sur des tâches plus longues et plus ambiguës. L’ajout de nouvelles règles au document n’est pas la priorité tant que ces limites ne sont pas levées.
