#!/usr/bin/env python3
# main.py — version ultra simple

import sys


def get_file():
    # 1) soit on passe le nom en argument:  python main.py test.html
    if len(sys.argv) > 1:
        return sys.argv[1]
    # 2) soit on le demande à l'utilisateur
    return input("Fichier HTML ? ").strip()


def main():
    name = get_file()

    # --- lecture du fichier ---
    try:
        with open(name, encoding="utf-8", errors="replace") as f:
            html = f.read()
    except FileNotFoundError:
        print("Fichier introuvable")
        return

    # --- on essaie d'utiliser le validateur de Marin ---
    try:
        from validator_marin import validate_html
        r = validate_html(html)

        print("\nRESULTAT :")
        if r.get("ok"):
            print("Le fichier est VALIDE")
        else:
            print("Le fichier contient des erreurs")

        for e in r.get("errors", []):
            print("Erreur:", e)

        for w in r.get("warnings", []):
            print("Avertissement:", w)

    # --- si le validateur n'existe pas encore, mini test très basique ---
    except Exception:
        print("(Validateur non trouvé → test très simple)")
        low = html.lower()
        if "<html" in low and "</html>" in low:
            print("Ça ressemble à du HTML correct.")
        else:
            print("Ça ne ressemble pas à du HTML.")


if __name__ == "__main__":
    main()
