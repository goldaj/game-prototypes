# Eleventh Floor

Prototype Pygame de construction de deck pendant une run : cartes, ennemis, choix de récompenses, événements, repos et boutique méta. Le code conserve une version sans minuterie.

## Installation et lancement

Depuis la racine du dépôt commun, avec Python 3.10 ou plus récent et un environnement virtuel :

```bash
cd eleventh-floor
python -m pip install -r requirements.txt
python main.py
```

L'interface se pilote à la souris. `main.py` rassemble les cartes, les entités de combat, les écrans et la logique de run. `save.default.json` fournit une sauvegarde initiale ; la progression personnelle dans `save.json` reste locale et est ignorée par Git.

Il s'agit d'un prototype en développement ; sa structure monolithique fait partie des axes de refactorisation possibles.

## Situer ce prototype parmi les autres jeux

| Projet | Expérience explorée | Organisation du code |
| --- | --- | --- |
| [Moonrail](https://github.com/goldaj/moonrail-narrative-deckbuilder) | Deckbuilding narratif, collection et progression persistante | Projet distinct, avec sa direction de produit et ses personnages |
| [Bestiaire](https://github.com/goldaj/roguelite-bestiary-deckbuilder) | Créatures, cartes et attrition persistante au fil des combats | Prototype autonome, moteur `core/` et tests ; progression encore à corriger |
| [Eleventh Floor](./) | Construire son deck pendant une run, choisir des récompenses, événements et boutique méta | Prototype Pygame concentré dans `main.py` |
| [Exploration sur tuiles](https://github.com/goldaj/tilemap-exploration-roguelite) | Se déplacer sur une grille, rencontrer des ennemis, gérer objets et boutique | Modules monde/combat/interface, tuiles et sprites |
| [Chess Roguelite](https://github.com/goldaj/chess-roguelite) | Déplacer des pièces d'échecs et acquérir des améliorations entre les affrontements | Plateau, IA, progression et interface souris |
| [Idle Clicker](https://github.com/goldaj/idle-clicker-tkinter) | Clics, revenus et achats avec coût dynamique | Interface de bureau Tkinter/ttkbootstrap |

Ces dépôts conservent des expériences distinctes, à différents niveaux d'avancement.

## Correction de combat et boss extrême optionnel

La fonctionnalité intégrée le 29 octobre 2026 corrige l'attaque d'un ennemi **déjà tué** avant la fin du tour. Après avoir vaincu le boss normal de l'étage 10, le joueur choisit désormais de **terminer la run en victoire** ou de tenter volontairement le boss extrême, avec nouvelle main/énergie et 25 % des PV max récupérés. Ce changement vise une progression plus cohérente, **sans prétendre garantir l'équilibrage global**. Lire [docs/OPTIONAL_EXTREME_BOSS.md](docs/OPTIONAL_EXTREME_BOSS.md).

Tests du moteur de combat sans ouvrir Pygame : `python -m unittest discover -s tests -v`. Contrôle graphique manuel encore nécessaire.


## Migration du 29 novembre 2026

DeckLite est devenu **Eleventh Floor**, dans `goldaj/python-game-prototypes/eleventh-floor/`. L'ancien dépôt `goldaj/decklite-roguelite-deckbuilder` (`master` à `bde810acc502a1ecf5e3880174ae4010667f09ff`) a été importé intégralement : 40 fichiers, empreintes et modes identiques dans le commit d'import `283c7a2d855df34685478216f88427542f1aa06d`. Les deux autres branches de l'ancien dépôt étaient déjà fusionnées (aucun commit exclusif). Le code de gameplay et le format des sauvegardes n'ont pas changé ; seuls le nom affiché, les lanceurs et l'intégration documentaire/CI ont été adaptés. Voir `docs/IMPORT_HISTORY.json` pour les références historiques et les deux PR fusionnées. Ce manifeste n'est pas une sauvegarde Git native ; l'historique original et les métadonnées GitHub ne sont pas transplantés. Les anciens workflows dans `.github/workflows/` sont conservés comme référence locale, les tests actifs passent par la CI du dépôt parent.
