# Projet Django - Gestion des rendez-vous médicaux

Depuis la racine du projet, utilisez ces commandes :

```powershell
uv run manage.py migrate
uv run manage.py createsuperuser
uv run manage.py runserver
```

La première commande crée/met à jour la base SQLite `Ichrak_Cheour.sqlite3` et initialise le groupe d'administration `Secrétaires`. Créez un superutilisateur si aucun compte administrateur n'existe déjà. L'interface d'administration est disponible sur `http://127.0.0.1:8000/admin/`.

Pour lancer les tests :

```powershell
uv run manage.py test
```