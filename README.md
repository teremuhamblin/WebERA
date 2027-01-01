<div align="center">

# 🛡️ WebERA

## Cyberdéfense moderne — posture, détection, réponse

**Projet de défense numérique inspiré de la rigueur des unités d’élite : discipline, doctrine, entraînement, résilience.**

<img src="assets/logo.png" alt="Logo WebERA" width="180">

![WebERA](assets/banner.svg)

[![Version](https://img.shields.io/badge/version-v3.1.0--stable-brightgreen?style=for-the-badge&logo=github)](docs/CHANGELOG.md)
[![CI](https://img.shields.io/github/actions/workflow/status/teremuhamblin/WebERA/ci.yml?style=for-the-badge&label=CI)](https://github.com/teremuhamblin/WebERA/actions)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

</div>

> [!NOTE] > **v3.1.0 COMCYBER — LID, LIO, F2I** — documentation complète et schémas SVG, après la **v3.0.0 Stable**. Voir [le guide RC](docs/RELEASE-CANDIDATE.md) et [le changelog](docs/CHANGELOG.md).  > [!IMPORTANT]
> WebERA est un projet **défensif et pédagogique** : protection des systèmes, détection, réponse à incident et sensibilisation. Aucun outil offensif, aucune technique d’intrusion.

## 🧭 Sommaire
- [🎯 Mission](#-mission)
- [🗺️ Doctrine](#️-doctrine)
- [📈 Feuille de route des versions](#-feuille-de-route-des-versions)
- [📚 Documentation](#-documentation)

## 🎯 Mission
Renforcer la posture de sécurité des particuliers, associations et petites structures face aux menaces modernes : rançongiciels, hameçonnage, compromission de comptes, attaques de la chaîne d’approvisionnement.

```mermaid
flowchart LR
    A[🔍 Veille] --> B[🛡️ Prévention]
    B --> C[📡 Détection]
    C --> D[🚨 Réponse]
    D --> E[🔁 Retour d’expérience]
    E --> A
```

## 🗺️ Doctrine
1. **Prévenir** : MFA, mises à jour, sauvegardes 3-2-1, moindre privilège.
2. **Détecter** : journaux, alertes, supervision.
3. **Répondre** : plan d’incident, confinement, communication.
4. **Apprendre** : retour d’expérience après chaque incident.

Références publiques : ANSSI (guides), Cybermalveillance.gouv.fr, NIST CSF, MITRE ATT&CK (défense).

## 📈 Feuille de route des versions
| Version | Étape | Contenu |
| --- | --- | --- |
| v1.0.0 | Initiale | Fondations, doctrine, documentation |
| v1.1.0 | Release | Guides de durcissement |


## 🎖️ COMCYBER — LID, LIO, F2I (v3.1.0)

Documentation complète, publique, défensive et pédagogique. LIO et F2I en contexte public uniquement.

![Organisation COMCYBER : LID, LIO, F2I](COMCYBER/assets/comcyber-organisation.svg)

- 🛡️ [LID — Lutte informatique défensive](COMCYBER/LID/README.md) · ![Cycle défensif LID](COMCYBER/LID/assets/lid-cycle-defensif.svg)
- ⚖️ [LIO — contexte public](COMCYBER/LIO/README.md) · ![LIO, contexte public](COMCYBER/LIO/assets/lio-contexte-public.svg)
- 🧭 [F2I — résilience informationnelle](COMCYBER/F2I/README.md) · ![F2I, résilience informationnelle](COMCYBER/F2I/assets/f2i-resilience-informationnelle.svg)

Vue d’ensemble : [COMCYBER/README.md](COMCYBER/README.md)
| v1.2.0 | Candidate | Checklists de contrôle |
| v1.3.0 | Alpha | Modèles de réponse à incident |
| v1.4.0 | Beta | Exercices et scénarios d’entraînement |
| v2.9.0 | Finale | Suite complète stabilisée |

## 📚 Documentation
- [Doctrine](docs/DOCTRINE.md) · [Durcissement](docs/DURCISSEMENT.md) · [Réponse à incident](docs/REPONSE-INCIDENT.md) · [Changelog](docs/CHANGELOG.md)

---

## 🔐 Version 2.0.0

- main protégée : revue obligatoire, commits signés
- Divulgation responsable, Dependabot, CodeQL, analyse de secrets
- SBOM, builds signés Sigstore/cosign
- [Modèle de menaces](docs/MODELE-MENACES.md) · [Conformité](docs/CONFORMITE.md) · [ADR](docs/adr/0001-doctrine-defensive.md)

| Version | Contenu |
| --- | --- |
| v1.6.0 | Gouvernance |
| v1.7.0 | Dependabot/CodeQL/secrets |
| v1.8.0 | SBOM/signatures |
| v1.9.0 | Menaces/ADR |
| v2.9.0 | Conformité ANSSI/ISO/OWASP |

---

## 📚 Documentation avancée v2.9.0

- [Écosystème sécurité France](docs/ECOSYSTEME-SECURITE.md)
- [Techniques de défense](docs/TECHNIQUES-DEFENSE.md)
- [Entraînement](docs/ENTRAINEMENT.md)

---

## 🎨 Types de défenses

![Prévention](assets/defense-prevention.svg)

![Détection](assets/defense-detection.svg)

![Réponse](assets/defense-reponse.svg)

![Résilience](assets/defense-resilience.svg)

![Identité](assets/defense-identite.svg)

![Réseau](assets/defense-reseau.svg)

---

## 🎖️ Contexte programmes de défense v2.9.0

[SCAF, MGCS, Scorpion, COMCYBER, SCCOA — contexte public](docs/PROGRAMMES-DEFENSE.md)

---

## 🎖️ Écosystème Défense v2.9.0

[Dépôts défense liés](docs/ECOSYSTEME-DEFENSE.md)

---

## 📦 Logiciel WebERA v2.9.0

```bash
pip install webera
webera doctrine
webera checklist
```

Publié dans GitHub Packages (conteneur GHCR + distribution Python).

---

## 🏅 Visa de sécurité & outils des armées v2.9.0

[ANSSI, CSPN, CESTI, DGA MI, Arcadia — contexte public](docs/VISA-SECURITE.md)

---

## ⚖️ Cadre juridique de la LIO v2.9.0

[COMCYBER, droit international, article L2321-2 — contexte public](docs/CADRE-JURIDIQUE-LIO.md)

---

## 🎖️ COMCYBER v2.9.0

[Dossier COMCYBER](COMCYBER/README.md) : [LID](COMCYBER/LID/README.md) et [LIO](COMCYBER/LIO/README.md), liés à la documentation.


---

## 💾 Où se trouve le logiciel WebERA

| Plateforme | Emplacement |
|---|---|
| 🪟 Windows | Package GHCR + artefacts Releases : https://github.com/teremuhamblin/WebERA/releases |
| 🐧 Linux | `docker pull ghcr.io/teremuhamblin/webera:latest` · https://github.com/teremuhamblin/WebERA/pkgs/container/webera |
| 🐍 Python | `pip install webera` (source dans `src/webera/`) |
