def saisir_notes():

    # Variables locales
    #==================
    is_end      = False       # Indiquer si fin ou pas
    grade_list  = []          # Liste de notes
    coeff_list  = []          # Liste de coefficients

    while not is_end:

        grade = input("\n Veillez entrer votre note ou le mot 'fin' pour quitter : >_ ")

        if grade == "fin":
            is_end = True
            continue
        else:
            try:
                grade = float(grade)     # BUG CORRIGÉ : Cast en float au lieu de int
            except ValueError:
                print("\n Erreur : Veuillez entrer un nombre positif ou le mot 'fin'.")
                print()
                continue
            else:
                # BUG CORRIGÉ : Double casting supprimé
                if grade <= 0:
                    print("\n Veuillez entrer une note positive")
                    print()
                    continue
                else:                    
                    grade_list.append(grade)

        ok = False

        while not ok:
            coeff = input("\n Veuillez entrer le coefficient correspondant : >_ ")            
            try:
                coeff = float(coeff)            
            except ValueError:
                print("\n Erreur : Veuillez entrer un nombre supérieur ou égal à zéro")
                print()
                continue
            else:
                # BUG CORRIGÉ : Double casting supprimé
                if coeff < 0:
                    print("\n Veuillez entrer un nombre supérieur ou égal à zéro.")
                    print()
                    continue
                else:
                    ok = True
                    coeff_list.append(coeff)

    return grade_list, coeff_list



def calculer_moyenne(notes, coeffs):
    # STYLE CORRIGÉ : Utilisation de la syntaxe idiomatique Python 'if not'
    if not notes or not coeffs:
        return 0.0
    
    else:         
        somme_numerateur = 0
        somme_denominateur = 0
        length = len(notes)

        for i in range(length):
            somme_denominateur += coeffs[i]
            somme_numerateur += notes[i] * coeffs[i]

        if somme_denominateur == 0:
            return 0.0
        else: 
            average = somme_numerateur / somme_denominateur

    return average

def afficher_resultat(moyenne):
    print("\n ============ RÉSULTATS ============")
    print(f" Votre moyenne est de {moyenne:.2f}")

    if moyenne < 10:
        print("\n Insuffisant")
    elif 10 <= moyenne < 12:
        print("\n Passable")
    elif 12<= moyenne < 14:
        print("\n Bien")
    elif 14<= moyenne < 16:
        print("\n Très bien")
    else:
        print("\n Excellent")


def main():
    # Visuel pour aider l'utilisateur
    #================================
    print("+--------- SAISIE DE NOTES ET DE COEFFICIENTS ---------+")
    print()
    print(" Actions possibles :")
    print()
    print("   1. Taper votre note à la demande")
    print("   2. Taper son coefficient par la suite")
    print("   3. Taper 'fin' dans la demande de note s'il n'y a plus de notes à saisir")
    print()

    # STYLE CORRIGÉ : Variable en anglais et sans accent
    real_grades, coefficients = saisir_notes()

    # Passage aux calculs
    #====================
    my_average = calculer_moyenne(real_grades, coefficients)

    # Affichage
    #==========
    afficher_resultat(my_average)

# BUG CORRIGÉ : Exécution sécurisée uniquement si le script est lancé directement
if __name__ == "__main__":
    main()
