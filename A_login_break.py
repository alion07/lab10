FJALEKALIMI_I_SAKTE = "tik12"

tentativa_maksimale = 3
tentativa_aktuale = 0

print("Ju lutem, futni fjalëkalimin. Ju keni 3 tentativa.")

while tentativa_aktuale < tentativa_maksimale:
    fjalekalimi_i_futur = input("Fjalëkalimi: ")

    if fjalekalimi_i_futur == FJALEKALIMI_I_SAKTE:
        print("Hyrje OK")
        break  
    else:
        tentativa_aktuale += 1
        tentativa_te_mbetura = tentativa_maksimale - tentativa_aktuale
        if tentativa_te_mbetura > 0:
            print(f"Fjalëkalim i gabuar. Ju kanë mbetur {tentativa_te_mbetura} tentativa.")
        else:
            print("Ju keni shteruar të gjitha tentativat.")

