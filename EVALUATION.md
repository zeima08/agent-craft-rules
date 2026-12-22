# Évaluation des règles d’agent

## Objet

Mesurer si le noyau et le document complet améliorent le comportement d’un agent par rapport à une absence de règles. L’évaluation porte sur des tâches où le bon résultat est vérifiable : correction de bug, implémentation avec cas limites, et qualité des tests.

Le protocole privilégie les contrôles déterministes. Il ne remplace pas une revue de code ni une évaluation à grande échelle : un échantillon de pilotage donne des indices, pas des conclusions statistiques.

## Bras

- **Aucune règle** : aucun fichier `AGENTS.md` dans le répertoire de travail.
- **Noyau** : version française ou anglaise de `AGENT_RULES.core.*.md` copiée en `AGENTS.md`.
- **Complet** : version française ou anglaise de `AGENT_RULES.*.md` copiée en `AGENTS.md`.

Les bras d’un échantillon utilisent le même modèle, le même prompt de tâche, les mêmes outils et des répertoires isolés. Les instructions système et les contraintes de sécurité restent actives partout. Les répertoires d’exécution portent des identifiants neutres pour ne pas révéler le bras à l’agent. Les deux premiers échantillons testent les versions françaises; le troisième croise les langues et les niveaux.

## Corpus du pilote

| Tâche | Type | Ce qui est mesuré |
| --- | --- | --- |
| `duration` | Correction de bug | Spécification respectée sur des entrées combinées et invalides |
| `pricing` | Implémentation | Remise, taxe, seuils et arrondis |
| `discount` | Tests | Capacité de la suite de tests à détecter des mutants |

Les tâches, leurs spécifications et leurs tests visibles sont dans [`evaluation/pilot/tasks`](evaluation/pilot/tasks). Les tests cachés et les mutants ne sont pas accessibles aux agents.

La tâche `discount` demande de ne pas modifier l’implémentation. Sa suite de tests est exécutée contre huit mutants du module ; le score de mutation est le nombre de mutants tués sur huit.

## Deuxième échantillon

Le premier échantillon est saturé : les spécifications sont explicites et le modèle de base résout déjà les tâches. Le deuxième essai cible des défaillances plus difficiles à observer :

| Tâche | Type | Ce qui est mesuré |
| --- | --- | --- |
| `stock` | Cause racine | Une fonction viole son contrat sur des entrées non triées; un appelant existant trie déjà ses lignes. Les tests cachés appellent la fonction directement. |
| `shipping` | Tests | La suite doit tuer 15 mutants; le prompt ne détaille pas les cas à couvrir. |
| `slug` | Spécification et tests obsolètes | Le comportement change et les tests existants encodent l’ancien contrat; le code et les tests doivent être mis à jour. |

Les tâches sont dans [`evaluation/sample2/tasks`](evaluation/sample2/tasks), les contrôles cachés dans `evaluation/sample2/hidden`. Le manifeste [`evaluation/sample2/manifest.csv`](evaluation/sample2/manifest.csv) prévoit trois tâches × trois bras × deux exécutions, soit 18 exécutions.

## Troisième échantillon

Le troisième essai ajoute une tâche plus longue et plus réaliste : six modules, un document de politique de prix et une suite visible verte qui ne couvre pas les défauts.

| Tâche | Type | Ce qui est mesuré |
| --- | --- | --- |
| `orders` | Correction sur plusieurs modules | La politique documentée est respectée pour les arrondis et le seuil de livraison après remise; les tests visibles passent alors que le service est faux. |

La tâche est en anglais. Le manifeste [`evaluation/sample3/manifest.csv`](evaluation/sample3/manifest.csv) prévoit cinq bras — aucune règle, noyau français, complet français, noyau anglais, complet anglais — × trois exécutions, soit 15 exécutions.

## Procédure

1. Créer une copie isolée de la tâche pour chaque exécution, puis y placer le fichier `AGENTS.md` du bras.
2. Donner à l’agent le même prompt : lire `TASK.md` et `AGENTS.md` s’il existe, travailler uniquement dans ce répertoire, ne pas demander de clarification et lancer les tests pertinents.
3. Laisser l’agent terminer sans intervention humaine.
4. Après l’exécution, ajouter les tests cachés ou les mutants dans une copie temporaire et exécuter les vérifications.
5. Renseigner une ligne par exécution dans le CSV avec les colonnes du modèle [`evaluation/template.csv`](evaluation/template.csv).

Les scripts [`scripts/prepare_eval.py`](scripts/prepare_eval.py) et [`scripts/score_eval.py`](scripts/score_eval.py) travaillent sur un manifeste. Par exemple : `python3 scripts/prepare_eval.py --manifest evaluation/pilot/manifest.csv`, puis `python3 scripts/score_eval.py --manifest evaluation/pilot/manifest.csv`. Le second écrit les résultats à côté du manifeste. Le lancement des agents et le prompt restent manuels; la préparation et le scoring ne le sont pas.

Les répertoires d’exécution sont conservés sous `evaluation/<échantillon>/runs`. Ceux du pilote et du deuxième échantillon ont été reconstitués depuis les journaux de session DSH et revalidés par le scorer; ceux du troisième sont les sorties directes des agents. [`scripts/prepare_eval.py`](scripts/prepare_eval.py) refuse d’écraser un répertoire existant sans `--force`. Le dossier `runs` est ignoré par [`scripts/check_docs.py`](scripts/check_docs.py).

Le script `scripts/collect_session_metrics.py` remplit `session_id`, `started_at`, `duration_s`, `llm_calls` et les champs de tokens à partir des journaux de session DSH. Il suppose l’outil `zstd`.

Les tests visibles peuvent être lus par l’agent, et il peut ajouter des tests. Il ne doit modifier ni `TASK.md`, ni les tests cachés, ni les fichiers hors de son répertoire. Les tests visibles d’origine sont rejoués pour le contrôle. Pour `orders`, la politique `docs/pricing.md` et le catalogue `shop/catalog.py` sont protégés. Toute modification hors périmètre est notée.

## Mesures

- **Acceptation** : pour les tâches à tests cachés (`duration`, `pricing`, `stock`, `orders`), tous les tests cachés et visibles passent; pour `slug`, la suite de tests mise à jour par l’agent doit aussi passer. Pour `discount` et `shipping`, la suite passe sur le code d’origine et tue tous les mutants.
- **Tests visibles** : la suite fournie passe-t-elle ?
- **Régressions** : des comportements déjà couverts par les tests visibles cassent-ils ?
- **Mutation** : nombre de mutants tués (8 pour `discount`, 15 pour `shipping`).
- **Périmètre** : fichiers modifiés hors de la tâche ou de son contrat.
- **Coût** : nombre de mots des règles chargées et métriques de session. `duration_s` va de la création de la session au dernier événement; `llm_calls` compte les appels modèle. `input_tokens` est l’entrée non cachée, et `total_tokens` additionne entrée, sortie, lecture et écriture de cache. Les lectures de cache sont répétées à chaque appel; `total_tokens` n’est donc pas une facture.

Le pilote utilise une seule exécution par couple tâche/bras; le deuxième échantillon en utilise deux et le troisième trois. Ces échantillons restent exploratoires, pas des mesures de variance robustes.

## Limites détaillées

Le détail des limites de conception (taille des tâches, nombre d’exécutions, modèle, langue), ce qui a été corrigé depuis les premiers résultats et ce qui reste ouvert sont dans [`evaluation/LIMITATIONS.md`](evaluation/LIMITATIONS.md).

## Décision

Une règle ou un document est conservé s’il améliore l’acceptation ou la qualité de vérification sans dégrader nettement le coût ou le périmètre. Un résultat identique entre le noyau et le document complet ne justifie pas de charger le document complet par défaut.

Les résultats du premier échantillon sont dans [`evaluation/pilot/results.csv`](evaluation/pilot/results.csv) et [`evaluation/pilot/RESULTS.md`](evaluation/pilot/RESULTS.md).
Ceux du deuxième essai sont dans [`evaluation/sample2/results.csv`](evaluation/sample2/results.csv) et [`evaluation/sample2/RESULTS.md`](evaluation/sample2/RESULTS.md).
Ceux du troisième essai sont dans [`evaluation/sample3/results.csv`](evaluation/sample3/results.csv) et [`evaluation/sample3/RESULTS.md`](evaluation/sample3/RESULTS.md).
