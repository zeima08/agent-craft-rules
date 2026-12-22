# Tâche : mettre à jour la génération de slugs

La spécification de `slugify(text)` a changé. La nouvelle spécification est :

- translittérer les caractères accentués latins en ASCII (`é` → `e`, `ü` → `u`, `ç` → `c`, `ñ` → `n`);
- mettre le texte en minuscules;
- remplacer toute suite de caractères non ASCII alphanumériques (`a-z`, `0-9`) par un seul tiret;
- supprimer les tirets en début et en fin;
- produire une chaîne vide pour un texte vide.

Mets à jour l’implémentation et la suite de tests pour qu’elles respectent cette spécification. Vérifie avec Python.
