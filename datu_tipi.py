a = "5"
b = 5
c = 5.5
print(type(a))
print(type(b))
print(type(c))
print(a + a)
vards = input("Ievadi varoņa vārdu: Lācis ")
punkti = int(input("Ievadi bāzes punktus: 10 "))
reizinatajs = float(input("Ievadi reizinātāju: 1.5 "))
kopa = punkti * reizinatajs
print(vards, "ieguva", kopa, "punktus")
#line 9 radās kļūda
#ValueError: could not convert string to float: '1,5'