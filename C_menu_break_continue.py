while True:
    print("\n--- MENU ---")
    print("1) Pershendetje")
    print("2) Katerkendeshi: perimeteri")
    print("3) Ndihme")
    print("0) Dalje")

    zgjedhja = input("Zgjidhni një opsion: ")

    if zgjedhja == '1':
        print("\nPërshendetje! Mirë se vini në program.")
        continue
    elif zgjedhja == '2':
        try:
            a = float(input("Futni gjatësinë e brinjës a: "))
            b = float(input("Futni gjatësinë e brinjës b: "))
            perimetri = 2 * (a + b)
            print(f"Perimetri i katërkëndëshit është: {perimetri}")
        except ValueError:
            print("Vlerat e futura nuk janë të sakta. Ju lutem, futni numra.")
        continue
    elif zgjedhja == '3':
        print("\n--- Ndihmë ---")
        print("Ky program ofron disa funksione bazë:")
        print("- Opsioni '1' shfaq një mesazh përshëndetës.")
        print("- Opsioni '2' llogarit perimetrin e një katërkëndëshi.")
        print("- Opsioni '0' mbyll programin.")
        continue
    elif zgjedhja == '0':
        print("\nProgrami po mbyllet. Mirupafshim!")
        break
    else:
        print("\nZgjedhje e pavlefshme. Ju lutem, provoni përsëri.")
        continue
