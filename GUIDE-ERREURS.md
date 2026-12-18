# Guide : provoquer puis corriger chaque erreur (un seul projet)

Projet : `mini-deployai` (FastAPI, port 8000). Mets-le dans UN depot GitHub (ex. `mini-deployai`).

## Boucle a repeter pour chaque scenario
1. Modifier le fichier indique.
2. `git add . && git commit -m "erreur Sx" && git push`
3. Dans DeployAI : deployer le projet -> observer l'echec et le diagnostic.
4. Corriger comme indique, `git commit` + `git push`, puis redeployer -> doit reussir.

## Reference (aucune modification)
Deployer tel quel. Resultat : deploiement reussi, page "DeployAI test OK" sur le port 8000.

## S1 - Dependance manquante
**Provoquer** : dans `main.py`, ajouter en premiere ligne :
    import requests
(`requests` n'est PAS dans requirements.txt)
**Erreur** : `ModuleNotFoundError: No module named 'requests'`
**Corriger** : ajouter une ligne `requests` dans `requirements.txt`.

## S2 - Erreur de configuration
**Provoquer** : dans `main.py`, ajouter apres les imports :
    import os
    DATABASE_URL = os.environ["DATABASE_URL"]
**Erreur** : `KeyError: 'DATABASE_URL'` (variable d'environnement absente)
**Corriger** : soit definir la variable `DATABASE_URL` dans les parametres du projet sur DeployAI, soit rendre le code tolerant :
    DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///test.db")

## S3 - Echec de build Docker
**Provoquer** : creer un fichier `Dockerfile` a la racine :
    FROM python:3.12-slim
    WORKDIR /app
    COPY requirements.txt .
    RUN pip install --no-cache-dir -r requirements.txt
    COPY config/settings.yml /app/config/settings.yml
    COPY . .
    EXPOSE 8000
    CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
(le fichier `config/settings.yml` n'existe pas)
**Erreur** : echec a la construction de l'image, fichier introuvable (`not found`).
**Corriger** : supprimer la ligne `COPY config/settings.yml ...` (ou creer le fichier `config/settings.yml`).
Pour revenir a la normale : supprimer le `Dockerfile` (DeployAI en generera un).

## S4 - Port deja utilise
**Provoquer** : deployer le projet (il reste en ligne), puis le redeployer depuis un second depot identique (ex. `mini-deployai-2`).
Si DeployAI choisit un autre port hote, voir le port avec `docker ps` puis l'occuper :
    docker run -d --name occupe -p 8000:80 nginx      (remplacer 8000 par le port hote reel)
**Erreur** : `port is already allocated`
**Corriger** : liberer le port : `docker rm -f occupe` (ou arreter l'ancien conteneur : `docker ps` puis `docker rm -f <nom>`), puis redeployer.

## S5 - Erreur non reconnue
**Provoquer** : dans `main.py`, ajouter en premiere ligne :
    import sys; print("Demarrage du service..."); sys.exit(1)
**Erreur** : le conteneur s'arrete (code 1) sans message d'erreur clair. DeployAI doit repondre avec une confiance basse.
**Corriger** : supprimer cette ligne.

## Retour a la normale entre deux essais
    git checkout -- .        (annule les modifications non commitees)
ou revenir au commit propre : `git revert HEAD` puis `git push`.
Nettoyer les conteneurs : `docker ps -a` puis `docker rm -f <nom>`.

## Pour le memoire, noter a chaque essai
Cause donnee par DeployAI, score de confiance, cause correcte (oui/non), temps de reponse (s),
et le temps de diagnostic manuel (logs bruts) compare au temps assiste.
