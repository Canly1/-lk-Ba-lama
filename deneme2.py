import random
karakter_adi = input("Karakterinizin ismini girin ")
guc = int(input("Guc seviyenizi girin (0-200): "))

canavar_gucu = random.randint(100, 200)
print("karşına çıkan canavarın gücü: " + str(canavar_gucu))

if guc > canavar_gucu:
	print("Vay be " + karakter_adi + "! Canavarı ezip geçtin.")
elif guc == canavar_gucu:
	print("Yenişemediniz, ikiniz de bitkinsiniz...")
else:
	print("Maalesef " + karakter_adi + ", canavar seni tek hamlede yedi.")

