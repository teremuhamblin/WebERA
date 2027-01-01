# 🏆 WebERA v3.0.0 — Stable

> Version majeure stable, finalisant la Release Candidate v2.9.5. Contenu strictement défensif et pédagogique, sources publiques uniquement.

## Périmètre stable
- Doctrine de cyberdéfense : prévenir, détecter, répondre
- Durcissement, réponse à incident, conformité et gouvernance documentées
- Package Python `webera` en version **3.0.0**, publié via GitHub Packages / GHCR selon le workflow de publication
- Site, README, changelog et Wiki harmonisés en **v3.0.0**

## Vérification rapide
```bash
python -m pip install -e .
python -c "import webera; print(webera.__version__)"
python -m pytest -q
```

## Publication
Release **Latest stable** (pas pre-release), annonce Discussions épinglée, Project et Wiki mis à jour, workflows verts sur `main`.
