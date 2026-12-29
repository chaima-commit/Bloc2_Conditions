Volume =float(input("Volume en m3: "))
if Volume > 0 and Volume <= 6 :
    a_payer = Volume * 2
    print("A payer : ", a_payer, "DH")
elif Volume >= 6 and Volume <= 14 :
     a_payer = 6 * 2 + (Volume - 6) * 5
     print("A payer : ", a_payer, "DH")
else :
     a_payer= 6 * 2 + 8 * 5 + (Volume - 14) * 8 
     print("A payer : ", a_payer, "DH")