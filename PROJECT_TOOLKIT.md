# Vérifier la syntaxe des neuf entrées Python et l’économie d’Idle Clicker

Base de comparaison sur `main` au commit `d75504e47953871ae1871d6ec227d524d8719977`. Le 26 décembre 2026, capacité `python-game-source-qa`, `game-balance-tooling` vérifiée sur Agent Toolkit 0.11.1 au commit `523e0e49f1f8b31658f267d4bbf9733318e4a02c`. Contrôle local facultatif avec Git et un clone privé autorisé. Aucun accès privé requis dans la CI publique.

## Reproduire depuis la racine

```powershell
$env:AGENT_TOOLKIT_DIR = 'D:\chemin\agent-toolkit'
python -B tools/validate_source.py
python -B -m unittest discover -s tests -q
python -B -m tools.check_toolkit
python -B tools/balance_tower_defense.py
```

Sous Windows avec Python 3.11.1, les 14 tests de la racine passent avant et après. Les deux tests complémentaires chargent les objets Git épinglés en mémoire.

- La liste de `tools/validate_source.py` fait foi. Les neuf fichiers se parsèrent dans les deux versions. Les diagnostics concordent aussi pour un fichier absent et un fichier mal formé en répertoire temporaire. Aucun test de syntaxe Python pour La Septième Aube qui est en HTML.
- Pour Idle Clicker, 5 coûts, 4 recommandations avec leur texte et 4 lots concordent exactement, y compris les entrées invalides, le revenu nul et une limite de quantité. Aucune action sur la partie.
- Le diagnostic local de Tower Defense a exécuté trois stratégies. Aucune partie graphique. Laisser les règles et les sauvegardes de chaque jeu dans son dossier. Pour revenir aux témoins utiliser uniquement les deux premières commandes.

## Maintenance

Le profil reste dans ce dépôt. Aucun changement de l’outil générique. Conserver les deux commandes, vérifier le catalogue, les tests et les écarts avant un changement de SHA. Aucune synchronisation automatique. La réversion de la PR retire uniquement le contrôle optionnel et sa documentation.
