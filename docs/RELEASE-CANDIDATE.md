# 🛡️ WebERA v2.9.5 — Release Candidate

> Version de validation préparant la **v3.0.0 Stable**. Contenu strictement défensif et pédagogique, sources publiques uniquement.

## Objectif
Valider la cohérence complète du projet avant la version majeure stable : doctrine, durcissement, détection, réponse à incident, documentation et chaîne de publication.

## Critères de sortie vers la v3.0.0
- Versions cohérentes : package, README, site, changelog, Wiki
- Workflows GitHub Actions verts sur `main` (CI, CodeQL, Pages, publication)
- Aucun lien interne cassé dans la documentation publiée
- Release v2.9.5 marquée **pre-release / Release Candidate**
- Annonce Discussions épinglée et Project mis à jour
- Revue des contenus : défensif, pédagogique, public uniquement

## Vérification rapide
```bash
python -m pip install -e .
python -c "import webera; print(webera.__version__)"
python -m pytest -q
```

## Suite
Si tous les critères sont verts, la **v3.0.0 Stable** finalise ce périmètre sans changement fonctionnel majeur, avec release Latest et package GHCR à jour.
