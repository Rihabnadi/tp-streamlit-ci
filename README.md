# TP04 — Tableau de bord des ventes

Projet indépendant du TP03, préparé selon le TP N° 4.

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Lancer l'application

```powershell
python -m streamlit run app.py
```

Le tableau de bord présente les ventes de janvier à avril, le total (780 €), les objectifs, un graphique et un tableau.

## Lancer les tests

```powershell
python -m pytest -q
```

Résultat attendu : `2 passed`.

## Vérifier le code

```powershell
python -m flake8 . --select=E9,F63,F7,F82
```

## Publier sur GitHub

Créez un dépôt vide nommé `tp-streamlit-ci`, puis exécutez dans ce dossier :

```powershell
git init
git add .
git commit -m "TP04 : application Streamlit et CI"
git branch -M main
git remote add origin https://github.com/VOTRE_COMPTE/tp-streamlit-ci.git
git push -u origin main
```

Remplacez `VOTRE_COMPTE` par votre identifiant GitHub.

## Branche de déploiement

```powershell
git switch -c prod
git push -u origin prod
git switch main
```

Dans Streamlit Community Cloud, créez l'application avec :
- Repository : `VOTRE_COMPTE/tp-streamlit-ci`
- Branch : `prod`
- Main file path : `app.py`

## Pipeline CI/CD

Le job `tests` installe les dépendances, vérifie le code avec flake8 et exécute pytest.

Le job `deploy` utilise `needs: tests` pour attendre la réussite des tests. La condition `if` limite son exécution aux push sur `main`. Il publie ensuite la version validée sur `prod`.

Important : ne poussez pas directement vos modifications sur `prod`. Le workflow doit disposer du droit d'écriture. Si une règle de protection bloque le push automatique, demandez au formateur de vérifier la configuration.

## Travail à remettre
- Lien du dépôt GitHub et de l'application Streamlit.
- Capture d'une pipeline réussie et d'une pipeline échouée.
- Explication : `needs` définit la dépendance entre jobs ; `if` conditionne l'exécution du job deploy.
