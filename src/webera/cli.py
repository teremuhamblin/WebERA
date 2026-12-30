"""CLI WebERA : doctrine, checklists, posture."""
import argparse

DOCTRINE = ["Prévenir", "Détecter", "Répondre", "Apprendre"]
CHECKLIST = ["MFA activé", "Mises à jour à jour", "Sauvegardes 3-2-1 testées", "Moindre privilège", "Journaux centralisés"]

def main(argv=None):
    p = argparse.ArgumentParser(prog="webera", description="WebERA — cyberdéfense moderne")
    p.add_argument("commande", nargs="?", default="doctrine", choices=["doctrine", "checklist", "version"])
    a = p.parse_args(argv)
    if a.commande == "doctrine":
        print("🛡️ Doctrine WebERA : " + " → ".join(DOCTRINE))
    elif a.commande == "checklist":
        for item in CHECKLIST:
            print(f"- [ ] {item}")
    else:
        from webera import __version__
        print(__version__)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
