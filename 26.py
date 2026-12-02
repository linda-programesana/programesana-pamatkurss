"""
Linda Lagzdiņa
Datums:2026.02.12.
Spēles mērķis: Aprēķināt varoņa cīņas punktus duelī, izmantojot viņa uzbrukuma spēku un veiksmes koeficientu.

"""
vards = input("Ievadi varoņa vārdu: ")

speks = int(input("Uzbrukuma spēks: "))

veiksme = float(input("Veiksmes koeficients: "))

rezultats = (speks ** 2) * veiksme // 2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")

#Formulas jēga: (uzbrukuma spēks ** 2) * veiksmes koeficents // 2. Šī formula aprēķina varoņa iegūtos punktus duelī, ņemot vērā viņa uzbrukuma spēku un veiksmes koeficientu. Uzbrukuma spēks tiek pacelts kvadrātā, kas nozīmē, ka lielāks uzbrukuma spēks ievērojami palielina iegūto punktu skaitu. Veiksmes koeficients darbojas kā reizinātājs, kas var palielināt vai samazināt gala rezultātu atkarībā no tā vērtības. Dalīšana ar 2 nodrošina, ka gala rezultāts nav pārāk liels, padarot to līdzsvarotu un piemērotu spēles kontekstam.