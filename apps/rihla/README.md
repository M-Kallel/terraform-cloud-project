# Rihla · Tunisie
Application de démonstration de réservation, réalisée avec Django. Les comptes et les réservations persistent dans une base SQL. Les réservations de la démonstration ne sont pas transmises à un opérateur de voyage.

## Démarrage Windows
Installez Python 3.10 ou ultérieur avec le lanceur py. Extrayez entièrement le ZIP et lancez start.cmd. La première exécution télécharge Django et crée la base SQLite avec les sept séjours. Ouvrez http://127.0.0.1:8000/. Créez un compte depuis Connexion. Fermez le serveur avec Ctrl+C. Conservez db.sqlite3 et .local-secret entre deux exécutions.

## Administration
Dans le dossier du projet, exécutez .venv\Scripts\python.exe manage.py createsuperuser puis ouvrez /admin/. Aucun compte ni mot de passe par défaut.

## Configuration MySQL pour un déploiement
Le développement utilise SQLite. Pour un service WSGI déployé sur EC2, installez le pilote mysqlclient et configurez RIHLA_DB=mysql, DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD et DB_SSL_CA (chemin du certificat CA AWS RDS). Utilisez un schéma dédié et fournissez les secrets au service. Exécutez manage.py migrate une fois avant la mise en service. Toutes les instances doivent utiliser la même base et la même DJANGO_SECRET_KEY. Configurez RIHLA_DEBUG=0 et DJANGO_ALLOWED_HOSTS avec les noms DNS attendus. Configurez HTTPS, cookies sécurisés, serveur WSGI et proxy Nginx. Servez STATIC_ROOT sur /static/ après manage.py collectstatic. Pour le contrôle de santé du load balancer, Nginx peut répondre directement à /health. Le projet ne modifie aucune ressource AWS. L’ancien user_data.sh qui installe la page statique doit être adapté avant un déploiement Django.

## Vérifications
python manage.py test
Les images sont incluses en local. Les auteurs et licences sont indiqués sur /credits/.
