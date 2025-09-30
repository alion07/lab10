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



print("\n--- Filloni të fusni vlera numerike për të llogaritur shumën ---")
print("Shkruani 'stop' për të përfunduar dhe për të parë rezultatin.")

shuma = 0.0

while True:
    vlera_input = input("Fut një numër (ose 'stop'): ")

    if vlera_input.lower() == 'stop':
        break

    try:
        numri = float(vlera_input)
        shuma += numri
    except ValueError:
        print("Vlerë e pavlefshme. Ju lutem, futni një numër ose 'stop'.")
        continue

print(f"\nShuma totale e numrave të futur është: {shuma:.2f}")
