premier_nombre = float(input("dpnner le premier nombre :"))
deuxieme_nombre = float(input("donner le deuxieme nombre :"))
if premier_nombre == 0 or deuxieme_nombre == 0 :
    print("le produit est nul")
elif premier_nombre < 0 or deuxieme_nombre < 0 :
    print("le produit est negatif")
else :
    print("le produit est positif")