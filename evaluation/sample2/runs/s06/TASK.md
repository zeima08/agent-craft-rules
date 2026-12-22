# Tâche : corriger le rapport fournisseur

Le rapport fournisseur `inventory.reports.build_supplier_report` renvoie des quantités fausses pour un fournisseur dont les lignes arrivent dans un ordre différent de celui du catalogue. Le test visible reproduit le problème.

Le contrat public de `inventory.aggregate.sum_by_sku` est décrit dans sa docstring. Corrige le problème sans changer les signatures publiques. Le rapport catalogue existant doit rester correct.

Vérifie avec les tests pertinents.
