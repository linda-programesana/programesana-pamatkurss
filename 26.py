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
