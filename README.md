# Prototypes de jeux

Une collection d’explorations de gameplay et d’interfaces : ce sont des prototypes, avec des fonctionnalités et une qualité variables. Plusieurs versions ont été développées avec l’aide d’une IA ; les attributions présentes dans les sources sont conservées.

| Prototype | Piste explorée | Exécution |
| --- | --- | --- |
| `poste-slime/` | Livraison, exploration et objets définis en JSON — version v3d | `python main.py` |
| `pixel-patchwork/` | Placement, rotation et combinaison de pièces — version v2d | `python main.py` |
| `pong/` | Pong et collisions entre balle et raquettes | `python pong.py` |
| `frog-crossing/` | Jeu de traversée avec interface Tkinter | `python main.py` |
| `maze-roguelite/` | Labyrinthe procédural, ennemis et objets | `python main.py` |
| `endless-platformer/` | Plateformes générées par segments et déplacement avec inertie | `python main.py` |
| `tower-defense/` | Vagues d’ennemis, tours et projectiles | `python main.py` |
| [`eleventh-floor/`](eleventh-floor/) | Deckbuilding roguelite, dix étages et boss extrême optionnel au onzième | `python main.py` |
| [`idle-clicker/`](idle-clicker/) | Jeu incrémental : or, revenus passifs, technologies, prestige | `python idle_clicker_v6_6_4.py` |
| [`la-septieme-aube/`](la-septieme-aube/) | Jeu de cartes narratif solo, progression et choix | Ouvrir `la_septieme_aube.html` dans un navigateur |

Les commandes se lancent depuis le dossier du prototype. Pour les jeux Python, installer Python 3 et, pour les jeux Pygame, `python -m pip install pygame` ou les dépendances du `requirements.txt` correspondant. Tkinter dépend de l’installation Python. La Septième Aube se lance directement dans un navigateur moderne, sans installation ni backend.

Les ressources nécessaires aux variantes Poste-Slime, Pixel Patchwork et Eleventh Floor accompagnent leurs sources. Les autres explorations dessinent leurs éléments dans le code. Les sauvegardes personnelles et environnements de développement restent locaux.

État de validation : analyse syntaxique des fichiers Python lors de l’import ; les sessions de jeu complètes, l’équilibrage, les performances et la compatibilité sur différentes machines restent à vérifier. Ces prototypes ne constituent pas des jeux finalisés.

Les deux copies locales de Poste-Slime v3d étaient identiques pour le code et les contenus JSON ; elles sont représentées par un seul dossier ici. Les autres projets existants sur GitHub ont été comparés avant l’import pour éviter de créer des copies de dépôts.

## Tower Defense : nouvelle boucle de gameplay (29 octobre 2026)

Le mini-jeu Tower Defense reçoit une **économie réelle de pièces, trois types de tours achetables et améliorables, des vagues progressives et un boss toutes les cinq vagues**. Code Pygame dans `tower-defense/main.py`, moteur de règles indépendant dans `tower-defense/rules.py`. Tests et simulateur de balance reproductible. L'ancienne version est préservée dans `tower-defense/legacy_main.py`. Lire [tower-defense/README.md](tower-defense/README.md).

## Eleventh Floor (29 novembre 2026)

Ancien DeckLite, importé comme huitième prototype autonome avec toutes ses ressources, ses tests et sa documentation. Voir [le guide du jeu](eleventh-floor/README.md). Sa suite hors écran est incluse dans les tests racine ; les sauvegardes locales ne sont pas versionnées.

## Idle Clicker (29 novembre 2026)

Import de la version v6.6.4 depuis l'ancien dépôt autonome, avec son moteur économique, ses tests et sa documentation. Les trois branches de développement sont déjà intégrées à la source. Voir [le guide du jeu](idle-clicker/README.md). La suite racine exécute ses tests hors écran ; les sauvegardes restent locales.

## La Septième Aube (29 novembre 2026)

Prototype autonome de deckbuilding narratif importé avec l'intégralité de ses sources et de sa documentation. Ouvrir [`la_septieme_aube.html`](la-septieme-aube/la_septieme_aube.html) dans un navigateur ; voir [le guide du jeu](la-septieme-aube/README.md). Les sept états historiques du dépôt d'origine sont conservés dans la branche `archive/la-septieme-aube-original` sous forme de commits reconstruits avec arbres Git identiques. Aucun changement de gameplay ; session de jeu non testée lors de l'import.
