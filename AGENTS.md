# Agent instructions — Game Prototypes

**Lire README.md puis docs/CHATGPT_PROJECT_HISTORY.md avant chaque changement.**

Projet : Collection de 10 prototypes de jeux autonomes : Poste-Slime, Pixel Patchwork, Pong, Frog Crossing, Maze Roguelite, Endless Platformer, Tower Defense, Eleventh Floor, Idle Clicker et La Septième Aube.

Règles : Conserver les dossiers de chaque jeu et leurs attributions ; commandes à exécuter dans chaque sous-dossier. Ne pas déclarer les jeux finalisés.

Préserver la provenance et ne jamais écraser les versions existantes. Documenter ce qui a réellement été testé. Après chaque modification, enrichir docs/CHATGPT_PROJECT_HISTORY.md si une instruction, décision ou nouveau dialogue pertinent est disponible ; séparer citations exactes des résumés et noter les dates seulement si certaines. Ne publier ni secrets ni données privées.

## Tower Defense v2 (2026-10-29)

Lire `tower-defense/README.md`. L'ancien jeu se trouve dans `tower-defense/legacy_main.py`; l'entrée active est `tower-defense/main.py`, avec moteur indépendant `tower-defense/rules.py`. Maintenir des tests purs sans interface et un benchmark de stratégie via `tools/balance_tower_defense.py`. Corriger l'équilibrage sur mesures puis test manuel, sans présumer de l'expérience du joueur. Ne pas supprimer les autres jeux.

## Eleventh Floor (2026-11-29)

Lire `eleventh-floor/AGENTS.md` avant d'intervenir dans ce jeu. Le dossier contient l'intégralité de la version importée de DeckLite et ses tests propres ; ne pas fusionner ses règles avec les autres deckbuilders. La suite racine appelle les tests du jeu en sous-processus depuis son dossier. L'historique antérieur est documenté dans `eleventh-floor/docs/IMPORT_HISTORY.json`.

## Idle Clicker (2026-11-29)

Lire `idle-clicker/AGENTS.md` avant d'intervenir. Le jeu reste autonome, avec son propre moteur économique, ses tests et ses sauvegardes locales. La suite racine appelle ses tests en sous-processus depuis son dossier. L'historique de l'import figure dans `idle-clicker/docs/IMPORT_HISTORY.json`.

## La Septième Aube (2026-11-29)

Lire `la-septieme-aube/AGENTS.md` avant d'intervenir. Le jeu reste autonome dans `la-septieme-aube/la_septieme_aube.html` et se lance dans un navigateur. Préserver ses règles, sa progression et sa sauvegarde locale. Ne pas imposer les dépendances ou tests des autres jeux à ce prototype.


## Socle commun des agents

Lorsque le référentiel privé du propriétaire est accessible via un accès autorisé ou une installation locale, charger ses instructions et les skills pertinents à une révision approuvée. Les règles locales, autorisations, branches et validations restent prioritaires. Signaler les accès manquants et ne pas publier de contenu privé. Cette intégration ne constitue pas une autorisation de déploiement, d'opération financière ou d'expérimentation.

## Contrôle facultatif · Vérifier la syntaxe des neuf entrées Python et l’économie d’Idle Clicker

Lire [le journal](docs/CHATGPT_PROJECT_HISTORY.md) et [le guide de reproduction](PROJECT_TOOLKIT.md). Conserver le témoin local autonome et vérifier la parité avant de modifier la révision du toolkit.
