# 🎖️ COMCYBER — Commandement de la cyberdéfense

> Documentation **publique, défensive et pédagogique** (WebERA v3.1.0). LIO et F2I sont présentées en **contexte public uniquement** : doctrine, cadre juridique et résilience. Aucune technique offensive ou d’influence n’est décrite.

![Organisation COMCYBER : LID, LIO, F2I](assets/comcyber-organisation.svg)

## Les trois volets

| Volet | Objet (présentation publique) | Documentation | Schéma |
|---|---|---|---|
| 🛡️ **LID** | Lutte informatique défensive : protéger, détecter, répondre | [LID/README.md](LID/README.md) | [lid-cycle-defensif.svg](LID/assets/lid-cycle-defensif.svg) |
| ⚖️ **LIO** | Lutte informatique offensive : doctrine et cadre juridique publics | [LIO/README.md](LIO/README.md) | [lio-contexte-public.svg](LIO/assets/lio-contexte-public.svg) |
| 🧭 **F2I** | Influence et information : résilience informationnelle publique | [F2I/README.md](F2I/README.md) | [f2i-resilience-informationnelle.svg](F2I/assets/f2i-resilience-informationnelle.svg) |

## Schémas des sous-dossiers

### 🛡️ LID — cycle défensif

![Cycle défensif LID](LID/assets/lid-cycle-defensif.svg)

### ⚖️ LIO — contexte public

![LIO, contexte public](LIO/assets/lio-contexte-public.svg)

### 🧭 F2I — résilience informationnelle

![F2I, résilience informationnelle](F2I/assets/f2i-resilience-informationnelle.svg)

## Rôle et doctrine (contexte public)

Le COMCYBER coordonne, au sein des armées françaises, la cyberdéfense : protection des systèmes et réseaux, détection des attaques, réponse à incident, et articulation avec les volets offensif et influence dans un cadre strictement encadré par le droit et la chaîne de commandement. WebERA en retient une lecture pédagogique : **prévenir, détecter, répondre, apprendre**.

## Principes WebERA

- **Défensif d’abord** : durcissement, hygiène numérique, supervision, réponse à incident.
- **Droit et contrôle** : toute action étatique s’inscrit dans un cadre juridique et une chaîne de décision.
- **Résilience** : esprit critique, vérification des sources, communication transparente.
- **Sources publiques uniquement** : publications officielles et documentation ouverte.

## Documents liés

- [Cadre juridique](../docs/CADRE-JURIDIQUE-LIO.md)
- [Écosystème sécurité](../docs/ECOSYSTEME-SECURITE.md)
- [Techniques de défense](../docs/TECHNIQUES-DEFENSE.md)

---

## 💾 Où se trouve le logiciel WebERA

| Plateforme | Emplacement |
|---|---|
| 🪟 Windows | Package GHCR + artefacts Releases : https://github.com/teremuhamblin/WebERA/releases |
| 🐧 Linux | `docker pull ghcr.io/teremuhamblin/webera:latest` · https://github.com/teremuhamblin/WebERA/pkgs/container/webera |
| 🐍 Python | `pip install webera` (source dans `src/webera/`) |
