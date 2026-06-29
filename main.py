menue_du_jour= [
    {
        "nom":"tiebb poisson","prix":2000
    },
    {
        "nom":"tiebb poulet","prix":1500
    },
    {
        "nom":"dibie","prix":1000
    }
]

def afficher_le_menu():
    print("==============bienvenue===============")
    print("choisissez une option :")
    print("option1 : menue du jour" )
    print("option2: supprimer un plat du panier")
    print("option3: liste de mes choix")
    print("optin4: vider mon panier")
    print("option5: facture")
    print("option6: exit")
    print("========================================")

def menue ():
    print("==============menue du jour===============")
    print("choisissez un plat :")
    print("tiebb poisson")
    print("tiebb poulet")
    print("dibie")
    print("========================================")



continuer = True
while continuer:
   afficher_le_menu()
   choix = input("faites votre choix :")
   if choix =="option1":
       print(menue())
       choix_plat = input("faites votre choix :")
afficher_le_menu()
continuer = False










