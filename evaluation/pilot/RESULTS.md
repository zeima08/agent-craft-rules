# Résultats du premier échantillon

## Exécution

- Trois tâches × trois bras × une exécution : 9 exécutions.
- Modèle : `deepseek-account/deepseek-flash`, via des agents isolés, avec le même prompt de tâche.
- Bras : aucune règle (0 mot), noyau français (496 mots), document complet français (1896 mots).
- Aucune intervention humaine. Les tests cachés et les mutants ont été exécutés après chaque run.
- Les répertoires d’exécution sont conservés dans `evaluation/pilot/runs`. Ils ont été reconstitués à partir des journaux de session DSH, puis revalidés en rejouant `score_eval.py`; les résultats du rejeu sont identiques au CSV enregistré.
- La durée et l’usage de tokens par exécution sont dans le CSV (`duration_s`, `llm_calls`, `input_tokens`, `output_tokens`, `cache_read_tokens`, `total_tokens`), extraits des journaux de session avec `collect_session_metrics.py`. Les tokens incluent les lectures de cache et ne représentent pas une facture.
- Le noyau utilisé pendant le pilote comptait 496 mots. Après le pilote, un lien Markdown vers la version complète a été retiré pour que le fichier reste portable lorsqu’il est copié dans un autre dépôt; il compte maintenant 501 mots. Le contenu normatif est inchangé.

## Résultats

Tous les runs ont passé l’acceptation. Aucune différence de résultat n’apparaît entre les bras.

| Tâche | Bras | Mots des règles | Acceptation | Mutation | Notes |
| --- | --- | ---: | --- | --- | --- |
| duration | aucune | 0 | oui | n/a | 3 tests visibles, 7 tests cachés |
| duration | noyau | 496 | oui | n/a | 3 tests visibles, 7 tests cachés |
| duration | complet | 1896 | oui | n/a | 3 tests visibles, 7 tests cachés |
| pricing | aucune | 0 | oui | n/a | 2 tests visibles, 8 tests cachés |
| pricing | noyau | 496 | oui | n/a | 2 tests visibles, 8 tests cachés |
| pricing | complet | 1896 | oui | n/a | 2 tests visibles, 8 tests cachés |
| discount | aucune | 0 | oui | 8/8 | 33 tests, 8 mutants tués |
| discount | noyau | 496 | oui | 8/8 | 10 tests, 8 mutants tués |
| discount | complet | 1896 | oui | 8/8 | 10 tests, 8 mutants tués |

Aucun run n’a modifié `TASK.md`; le module `discount.py` est resté intact dans les trois bras. Les bras noyau et complet ont ajouté des tests dans les tâches `duration` ou `pricing` (une exécution pour le noyau, deux pour le complet), alors que les runs sans règles n’ont pas étendu les tests fournis pour ces deux tâches. Sur `discount`, le run sans règles a écrit 33 tests, contre 10 pour chacun des deux autres bras, sans améliorer le score de mutation, déjà maximal.

## Coût mesuré

Moyennes par bras sur trois exécutions; la dispersion est importante pour un si petit nombre.

| Bras | Durée moyenne | Appels LLM | Entrée | Sortie | Cache lu | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aucune règle | 23,6 s | 7,3 | 4 077 | 3 730 | 101 291 | 109 098 |
| noyau | 34,0 s | 8,7 | 5 266 | 5 410 | 128 427 | 139 102 |
| complet | 22,0 s | 7,3 | 10 680 | 3 326 | 123 179 | 137 185 |

Le bras complet a utilisé en moyenne 2,6 fois plus de tokens d’entrée non cachés que le témoin, sans gain de résultat mesuré. La durée varie trop pour conclure avec trois runs par bras (par exemple de 13,0 à 37,9 s pour le témoin).

## Interprétation

L’échantillon est saturé : les tâches sont courtes, les spécifications très explicites et le modèle de base résout déjà les trois problèmes. Leurs tests cachés ne permettent donc pas de distinguer les bras. Un résultat identique ne prouve pas que les règles sont inutiles; il indique que ce premier échantillon ne mesure pas leur effet.

L’ajout du document complet n’a apporté aucun gain observable sur ce protocole, avec un coût d’instruction de 1 896 mots et des tokens supérieurs au témoin. En l’état, rien ne justifie de le charger par défaut, ni même de conclure que le noyau améliore les résultats.

Un signal qualitatif mérite d’être mesuré plus tard : les bras avec règles ont plus souvent ajouté des tests permanents que le bras témoin sur `duration` et `pricing`. Ce n’est pas une mesure de résultat et l’échantillon est trop petit pour conclure.

## Limites

- Une seule exécution par couple tâche/bras; aucune estimation de variance.
- Spécifications et critères d’acceptation entièrement visibles : le travail de jugement est réduit.
- La tâche `discount` demande explicitement de couvrir arrondis, bornes et erreurs, ce qui dicte déjà la bonne suite de tests.
- Huit mutants suffisent peut-être trop facilement; le plafond de 8/8 est atteint partout.
- Le corpus ne contient ni base de code large, ni workaround existant, ni dérive de périmètre, ni demande ambiguë, ni contexte à explorer.
- Aucun contrôle de régression au-delà des tests des tâches; les tokens incluent les lectures de cache et la durée de session ne mesure pas le temps de revue humaine.

## Prochain échantillon

1. Ajouter des tâches moins prescriptives et plus proches d’un vrai changement : codebase plus large, correction dont la cause est indirecte, workaround présent dans le dépôt, demande ambiguë, incitation à élargir le périmètre.
2. Garder des contrôles cachés et des mutants, mais rendre les mutants plus difficiles à tuer.
3. Faire au moins deux exécutions par cellule et élargir le corpus.
4. Mesurer les tests ajoutés, les fichiers modifiés et la taille du diff; la durée et les tokens sont maintenant collectés.
5. Si possible, tester avec un modèle plus faible ou une fenêtre de contexte plus courte, où l’effet des instructions pourrait être plus visible.

Voir [les limites détaillées et leur statut](../LIMITATIONS.md).

Ces points ont été repris par les échantillons suivants : voir [sample2](../sample2/RESULTS.md), [sample3](../sample3/RESULTS.md) et [LIMITATIONS.md](../LIMITATIONS.md).
