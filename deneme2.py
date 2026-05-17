import random
karakter_adi = input("Karakterinizin ismini girin ")
guc = int(input("Guc seviyenizi girin (0-200): "))

sans = random.randint(1, 100)

canavar_gucu = random.randint(100, 200)
print("karşına çıkan canavarın gücü: " + str(canavar_gucu))

if sans>90:
	guc = guc * 2
	print("MÜTHİŞ! Kritik attın adamın resmen içinden geçtin")
	print(f"Yeni gücün : {guc}")
if guc>canavar_gucu:
	 print("Vay be " + karakter_adi + "! O sürtüğü nasıl yendin ama.")
elif guc == canavar_gucu:
	 print("2 nizde aptalsınız yenemediniz birbirinizi...")
else:
	 print("Maalesef " + karakter_adi + ", canavar seni tek hamlede yedi APTAL .")



