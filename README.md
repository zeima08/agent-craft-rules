# Agent Rules — README

## English

This directory contains two tiers of source-grounded instructions for software-coding agents, each in English and French:

- [`AGENT_RULES.core.en.md`](AGENT_RULES.core.en.md) — English core rules. Load this by default.
- [`AGENT_RULES.en.md`](AGENT_RULES.en.md) — English full rules. Use as a reference.
- [`AGENT_RULES.core.md`](AGENT_RULES.core.md) — French core rules. Load this by default.
- [`AGENT_RULES.md`](AGENT_RULES.md) — French full rules. Use as a reference.

They combine selected guidance from Lauren Tan (@poteto) and Robert C. Martin (“Uncle Bob”) into practical agent behavior. They are an editorial synthesis—not an official manifesto, a verbatim book summary, or a claim that every recommendation is universal. The rule files deliberately omit this bibliography; it lives here so source notes do not consume every agent context.

### Evaluation status

The included limited evaluation (42 agent runs across three samples) did not measure a benefit from the core or full rules on its acceptance or mutation criteria; the full rules increased input tokens. These are exploratory results, not proof that the rules are useless. See [`EVALUATION.md`](EVALUATION.md) and [`evaluation/LIMITATIONS.md`](evaluation/LIMITATIONS.md).

### Integrate the rules

1. Choose one language and one tier. Load the core file by default; keep the full file for detailed reference or tasks that need it. Do not load both languages in the same agent context; that duplicates instructions and wastes tokens.
2. Copy or link the chosen file (normally the core) from the repository’s existing agent-instruction entry point (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or the equivalent for that tool). Keep one canonical copy.
3. Retain project-specific constraints and safety requirements. The rulebook is a baseline, not permission to override user requirements, higher-priority instructions, or the repository’s tested conventions.
4. Put enforceable project rules in code, types, tests, linters, and CI where practical. Keep the instruction file for decisions that genuinely require judgment.
5. Review the rulebook when recurring mistakes or the project’s workflow change. Avoid adding a paragraph for every one-off correction.

### Check the documents

Run [`scripts/check_docs.py`](scripts/check_docs.py) with Python 3: `python3 scripts/check_docs.py`. It checks French/English structural parity, citation integrity in this README, local Markdown links, citation markers in the rule files, and the 600-word limit for each core file. It needs no network access. The evaluation protocol and pilot fixtures are in [`EVALUATION.md`](EVALUATION.md); detailed limitations and their status are in [`evaluation/LIMITATIONS.md`](evaluation/LIMITATIONS.md).

### What the agent rules prioritize

The rulebook organizes the work loop as: understand the requested outcome; inspect only relevant context; reproduce and diagnose failures; prevent recurring mistakes at the strongest useful layer; make a small, readable change; verify the real behavior; report the change, the evidence, and the remaining risks or work.

Lauren Tan’s posts and talk emphasize shaping the codebase and using deterministic checks before relying on prose, then turning repeated corrections into architectural or automated fixes.[1][2][5]
Her debugging guidance calls for reproducing bugs, writing a failing test where practical, and checking the impact beyond the diff; reusable CLI tools and feature maps help agents navigate and verify the actual product.[12][13]
She treats the codebase as one of the agent’s largest inputs: a workaround left in the repository can be copied as the established pattern, so a correction should remove the faulty example, not merely add prose. Her team concentrates review on verification artifacts (videos, screenshots, diagrams, state machines) and gives agents a running app through feature maps and reusable CLIs. She cites and endorses a report that verification consumes far more of the token budget than code generation, and cautions that property-based and formal checks are additional layers, not a silver bullet; automation should wait until the change–verify–fix loop is reliable. She also recommends reading the code: every retained file teaches the next agent, and an agent should reread its own diff. [5]
She also recommends starting with few added instructions and keeping only text that survives an audit and empirical evaluation; this is not a reason to remove safety requirements or explicit project constraints.[11][14]
For ambiguous goals, restate the intent; for consequential design choices, compare options or prototype before committing.[4][15]
Clean Code contributes intention-revealing names, focused functions, straightforward logic, minimal dependencies, and readable, repeatable tests.[6][7][9][10][19][21]
The public First Principles article and the simple-design chapter also inform the rules: Beck’s four simple-design criteria (tests pass, no duplication, expresses intent, minimizes entities), the advice that high-level policy should not depend on low-level detail and that dependencies cross architectural boundaries toward stable abstractions, and the Boy Scout rule applied within the change’s scope.[6][18][20][23]
Cleanup happens while writing, in small steps with tests green, without becoming an unrelated project-wide cleanup.[16][20]

### Reconcile differences instead of copying slogans

Lauren describes a team that removed or prohibited most comments because they were stale, unenforceable, or used to justify workarounds. Clean Code also warns against frivolous and obsolete comments, while recognizing that a useful comment can explain something the code cannot express clearly. The rulebooks therefore reject comments that restate code or excuse a hack, but preserve concise explanations of non-obvious constraints, invariants, and rationale. [3][5][8]

Likewise, “start with nothing” is treated as a way to avoid premature tool and instruction bloat—not as a ban on useful tooling. Add skills, CLIs, feature maps, or documentation only when they solve an observed need, and maintain them if agents rely on them. [11][13]

Simplicity and room to grow: the rules reject speculative features, but Clean Code’s “First Principles” article treats YAGNI as an invitation to count the cost of flexibility, not as a ban on making room for real, documented growth. The rules preserve simplicity while allowing structure for understood, near-term variation. [20]

### Research scope and limits

- The author is **Lauren Tan**, who posts as [`@poteto`](https://x.com/poteto), not “Lauren Tran.” I reviewed selected public posts from her X profile and the AI Engineer talk page/transcript. [22][5] The `xurl` CLI was unavailable in this environment, so the X review used public post permalinks and indexed post content; it was not an exhaustive export of her timeline.
- For Robert C. Martin, I consulted the public InformIT articles used here (“What Is Clean Code?”, “Keeping the Code Clean”, “First Principles”) and accessible publisher previews of the second edition of *Clean Code*. I did not read the complete paid books; the rules do not claim to summarize every chapter.
- The second edition lists a chapter on AI/LLMs and programming by prompt. Its accessible preview was not used to infer detailed AI-specific rules beyond the published chapter information. [17]
- Chapter 18, “Simple Design,” is credited to Kent Beck in the publisher preview. Its design advice is identified as a contribution included in *Clean Code*, not misattributed as a direct Uncle Bob quotation. [18]
- The citations support the ideas and source attribution; the actual commands are a synthesis written for agents. Where the sources differ, the README explains the chosen compromise.

## Français

Ce dossier contient deux niveaux de consignes pour agents de programmation, appuyés sur des sources, dans chaque langue :

- [`AGENT_RULES.core.md`](AGENT_RULES.core.md) — règles essentielles en français. À charger par défaut.
- [`AGENT_RULES.md`](AGENT_RULES.md) — règles complètes en français. À consulter comme référence.
- [`AGENT_RULES.core.en.md`](AGENT_RULES.core.en.md) — règles essentielles en anglais. À charger par défaut.
- [`AGENT_RULES.en.md`](AGENT_RULES.en.md) — règles complètes en anglais. À consulter comme référence.

Ils synthétisent des conseils choisis de Lauren Tan (@poteto) et de Robert C. Martin (« Uncle Bob ») en comportements pratiques pour un agent. Ce n’est ni un manifeste officiel, ni un résumé mot à mot des livres, ni l’affirmation que chaque recommandation s’applique partout. Les fichiers de règles omettent volontairement cette bibliographie; elle est ici pour que les notes de source ne consomment pas chaque contexte d’agent.

### État de l’évaluation

L’évaluation limitée incluse (42 exécutions d’agents sur trois échantillons) n’a pas mesuré de bénéfice du noyau ni du document complet sur ses critères d’acceptation ou de mutation; le document complet a augmenté les tokens d’entrée. Ces résultats sont exploratoires et ne prouvent pas que les règles sont inutiles. Voir [`EVALUATION.md`](EVALUATION.md) et [`evaluation/LIMITATIONS.md`](evaluation/LIMITATIONS.md).

### Intégrer les règles

1. Choisis une langue et un niveau. Charge le noyau par défaut; garde la version complète pour la référence détaillée ou les tâches qui en ont besoin. Ne charge pas les deux langues dans le même contexte d’agent : cela dupliquerait les consignes et gaspillerait des tokens.
2. Copie ou relie la version choisie (normalement le noyau) depuis le fichier de consignes déjà utilisé par le dépôt (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md` ou l’équivalent de l’outil). Garde une seule copie canonique.
3. Conserve les contraintes propres au projet et les exigences de sécurité. Ce document est un socle; il ne permet pas d’ignorer la demande de l’utilisateur, les instructions prioritaires ou les conventions vérifiées du dépôt.
4. Place les règles qu’on peut imposer dans le code, les types, les tests, le linter ou la CI lorsque c’est faisable. Garde dans les instructions les décisions qui exigent réellement du jugement.
5. Révise les règles si les erreurs récurrentes ou le processus du projet changent. N’ajoute pas un paragraphe pour chaque correction ponctuelle.

### Vérifier les documents

Lance [`scripts/check_docs.py`](scripts/check_docs.py) avec Python 3 : `python3 scripts/check_docs.py`. Le script vérifie la parité structurelle français/anglais, l’intégrité des citations dans ce README, les liens Markdown locaux, l’absence de marqueurs de citation dans les fichiers de règles et la limite de 600 mots par fichier du noyau. Il ne demande aucun accès réseau. Le protocole d’évaluation et les tâches du pilote sont dans [`EVALUATION.md`](EVALUATION.md); les limites détaillées et leur statut sont dans [`evaluation/LIMITATIONS.md`](evaluation/LIMITATIONS.md).

### Priorités des règles d’agent

La boucle de travail est organisée ainsi : comprendre le résultat demandé; lire uniquement le contexte utile; reproduire et diagnostiquer les problèmes; prévenir les erreurs récurrentes au niveau le plus fiable; faire un changement local et lisible; vérifier le comportement réel; résumer le changement, les preuves et les risques ou travaux restants.
Les publications et l’exposé de Lauren Tan insistent sur l’amélioration du codebase et l’usage de contrôles déterministes avant la prose, puis la transformation des corrections répétées en améliorations d’architecture ou contrôles automatiques.[1][2][5]
Ses conseils de débogage demandent de reproduire les bugs, d’écrire un test qui échoue lorsque c’est faisable et d’inspecter l’impact au-delà du diff; des CLI et cartes de fonctions réutilisables aident les agents à parcourir et vérifier le produit réel.[12][13]
Elle considère le codebase comme l’une des plus grandes entrées de l’agent : un contournement laissé dans le dépôt peut être recopié comme le motif établi, donc une correction doit supprimer l’exemple fautif, pas seulement ajouter de la prose. Son équipe concentre la revue sur des artefacts de vérification (vidéos, captures, diagrammes, machines à états) et donne à l’agent une application exécutable via des cartes de fonctions et des CLI réutilisables. Elle cite et valide un constat selon lequel la vérification consomme bien plus de tokens que la génération de code, et rappelle que les tests de propriétés et les vérifications formelles sont des couches supplémentaires, pas une solution magique; l’automatisation attend que la boucle modifier–vérifier–corriger soit fiable. Elle recommande aussi de lire le code : chaque fichier conservé enseigne le prochain agent, et un agent doit relire son propre diff. [5]
Elle recommande aussi de commencer avec peu d’instructions ajoutées et de ne garder que le texte qui résiste à l’audit et à une évaluation empirique; cela ne justifie jamais de supprimer une exigence de sécurité ou une contrainte explicite du projet.[11][14]
Si l’objectif est ambigu, reformule-le; pour une décision de conception importante, compare les options ou prototype avant de t’engager.[4][15]
Clean Code apporte les noms révélant l’intention, les fonctions ciblées, une logique directe, peu de dépendances et des tests lisibles et répétables.[6][7][9][10][19][21]
L’article public First Principles et le chapitre de conception simple ajoutent les quatre critères de conception simple associés à Kent Beck (tests verts, pas de duplication, intention exprimée, minimum d’éléments), le conseil que les règles de haut niveau ne dépendent pas des détails bas niveau et que les dépendances traversent les frontières architecturales vers les abstractions stables, ainsi que la règle du boy-scout appliquée dans le périmètre du changement.[6][18][20][23]
Le nettoyage se fait pendant l’écriture, par petits pas avec des tests verts, sans devenir un grand chantier sans rapport.[16][20]

### Réconcilier les différences plutôt que répéter des slogans

Lauren décrit une équipe qui a supprimé ou interdit la plupart des commentaires parce qu’ils devenaient obsolètes, ne pouvaient pas être imposés ou servaient à justifier des contournements. Clean Code met aussi en garde contre les commentaires frivoles ou périmés, tout en reconnaissant qu’un commentaire utile peut expliquer ce que le code ne peut pas exprimer clairement. Les règles rejettent donc les commentaires qui paraphrasent le code ou excusent un hack, mais gardent les explications concises des contraintes, invariants et raisons non évidentes. [3][5][8]

De même, « commencer avec rien » signifie éviter d’ajouter trop tôt des outils et des consignes, pas interdire les outils utiles. N’ajoute des compétences, CLI, cartes de fonctions ou documents que lorsqu’ils répondent à un besoin observé; maintiens-les si les agents s’y fient. [11][13]

Simplicité et place pour l’évolution : les règles rejettent les fonctionnalités spéculatives, mais l’article « First Principles » de Clean Code présente YAGNI comme une invitation à évaluer le coût de la flexibilité, pas comme une interdiction de faire de la place à une croissance réelle et documentée. Les règles conservent la simplicité tout en autorisant une structure pour une variation comprise et proche. [20]

### Périmètre et limites de la recherche

- L’autrice est **Lauren Tan**, qui publie sous [`@poteto`](https://x.com/poteto), et non « Lauren Tran ». J’ai consulté plusieurs publications publiques de son compte X et la page/transcription de l’exposé AI Engineer. [22][5] L’outil `xurl` n’était pas disponible; j’ai donc utilisé des liens directs vers des publications publiques et leur contenu indexé. Ce n’est pas une exportation exhaustive de sa chronologie.
- Pour Robert C. Martin, j’ai consulté les articles publics InformIT utilisés ici (« What Is Clean Code? », « Keeping the Code Clean », « First Principles ») et les extraits accessibles de l’éditeur pour la deuxième édition de *Clean Code*. Je n’ai pas lu l’intégralité des livres payants; les règles ne prétendent pas résumer tous les chapitres.
- La deuxième édition comprend un chapitre sur l’IA/les LLM et la programmation par prompt. L’extrait accessible n’a pas servi à inventer des règles détaillées sur l’IA au-delà des informations publiées sur ce chapitre. [17]
- Le chapitre 18, « Simple Design », est attribué à Kent Beck dans l’extrait éditeur. Ses conseils sont signalés comme une contribution incluse dans *Clean Code*, et non attribués à tort à Uncle Bob. [18]
- Les citations documentent les idées et leur provenance; les consignes concrètes sont une synthèse rédigée pour des agents. Les compromis retenus entre les sources sont expliqués dans ce README.

## Sources

[1] https://x.com/poteto/status/2111133080526495985 — Lauren Tan (@poteto): inverse pyramid and agent trust
[2] https://x.com/poteto/status/2089067865098113024 — Lauren Tan (@poteto): eliminate recurring agent mistakes
[3] https://x.com/poteto/status/2110758788525621282 — Lauren Tan (@poteto): comments, types, APIs and lint
[4] https://x.com/poteto/status/2104744961904394699 — Lauren Tan (@poteto): restate goals and problem
[5] https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine — Lauren Tan: AI Engineer talk and transcript. Key sections: [inverse pyramid](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=127s), [copied workarounds](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=264s), [nuance and APIs](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=324s), [comments](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=498s), [verification](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=578s), [verification cost](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=725s), [automation](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=931s).
[6] https://www.informit.com/articles/article.aspx?p=1235624&seqNum=3 — Robert C. Martin: What Is Clean Code?
[7] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch04.xhtml — Clean Code 2e: Meaningful Names
[8] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch05.xhtml — Clean Code 2e: Comments
[9] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch08.xhtml — Clean Code 2e: Function Heuristics
[10] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch15.xhtml — Clean Code 2e: Clean Tests
[11] https://x.com/poteto/status/2065261102888575028 — Lauren Tan (@poteto): start with no extra rules; observe repeated failures
[12] https://x.com/poteto/status/2069824386283319343 — Lauren Tan (@poteto): Loops You Can Trust, reproduce, test, inspect blast radius
[13] https://x.com/poteto/status/2094457600259842065 — Lauren Tan (@poteto): pstack guide part 1, CLI and feature maps
[14] https://x.com/poteto/status/2128595523787431957 — Lauren Tan (@poteto): audit instructions and evaluate them empirically
[15] https://x.com/poteto/status/2097732320606507506 — Lauren Tan (@poteto): research, planning and prototype alternatives
[16] https://www.informit.com/articles/article.aspx?p=101166 — Robert C. Martin: Keeping the Code Clean (test-driven cleaning and cleaning while writing)
[17] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch17.xhtml — Clean Code 2e: AIs, LLMs, and God Knows What
[18] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch18.xhtml — Clean Code 2e: Simple Design (Kent Beck chapter)
[19] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch14.xhtml — Clean Code 2e: Testing Disciplines
[20] https://www.informit.com/articles/article.aspx?p=3222335 — Robert C. Martin: First Principles (SRP, OCP, DIP, YAGNI, and tests through refactoring)
[21] https://www.oreilly.com/library/view/clean-code-a/9780135398586/ch10.xhtml — Clean Code 2e: One Thing
[22] https://x.com/poteto — Lauren Tan (@poteto): public X profile
[23] https://www.informit.com/articles/article.aspx?p=1235624&seqNum=6 — Robert C. Martin: The Boy Scout Rule (in What Is Clean Code?)

## License / Licence

MIT. See [LICENSE](LICENSE). The license covers the original text and scripts in this repository; cited external sources remain under their own terms.

MIT. Voir [LICENSE](LICENSE). La licence couvre le texte et les scripts originaux de ce dépôt; les sources externes citées restent soumises à leurs propres conditions.
