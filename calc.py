# calculatrice
def addition(a: float, b: float) -> float:
    return a + b


def soustraction(a: float, b: float) -> float:
    return a - b


def multiplication(a: float, b: float) -> float:
    return a * b


def division(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b


def puissance(a: float, b: float) -> float:
    return a ** b


def lire_nombre(message: str) -> float:
    while True:
        saisie = input(message).replace(",", ".").strip()
        try:
            return float(saisie)
        except ValueError:
            print("Entrée invalide : veuillez saisir un nombre (ex. 12 ou 3.5).")


def choisir_operation() -> str:
    print("\nChoisissez l'opération à effectuer :")
    print("  1. Addition (+)")
    print("  2. Soustraction (-)")
    print("  3. Multiplication (*)")
    print("  4. Division (/)")
    print("  5. Puissance (**)")
    return input("Votre choix (1-5) : ").strip()


def executer_calculatrice() -> None:
    operations = {
        "1": ("Addition", addition),
        "2": ("Soustraction", soustraction),
        "3": ("Multiplication", multiplication),
        "4": ("Division", division),
        "5": ("Puissance", puissance),
    }

    while True:
        a = lire_nombre("\nEntrez la première variable (a) : ")
        b = lire_nombre("Entrez la deuxième variable (b) : ")
        choix = choisir_operation()

        if choix not in operations:
            print("Choix invalide : sélectionnez un numéro entre 1 et 5.")
            continue

        nom_op, fonction_op = operations[choix]
        try:
            resultat = fonction_op(a, b)
            print(f"Résultat ({nom_op}) : {resultat}")
        except ValueError as erreur:
            print(f"Erreur : {erreur}")

        continuer = input("\nVoulez-vous faire un autre calcul ? (o/n) : ").strip().lower()
        if continuer != "o":
            print("Fin du programme.")
            break


if __name__ == "__main__":
    executer_calculatrice()