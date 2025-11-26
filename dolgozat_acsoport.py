"""
A csoport
Szimuláljuk egy 20 oldalú D&D kocka 100 db dobását! A dobásokat egy listában tároljuk! Majd oldjuk meg a következő feladatokat!
Minden feladat előtt a program írja ki a feladat sorszámát!

1. Volt-e 6-os a dobások között?
2. Hányadikra sikerült először 18-nál nagyobbat dobni?
3. Hány darab 1-est dobtak?
4. Melyik volt a legnagyobb dobás a 10-nél kisebbek közül, és hányadik dobás volt?
5. Mennyi a 4-es dobások szorzata?
"""

import random
dobasok_szama = 100
dobasok = [random.randint(1, 21) for i in range (dobasok_szama)]
print(f"A dobások számai: {dobasok}")

#Volt-e hatos

print("1. Volt-e 6-os dobás a listában?")
van_hatos = 6 in dobasok
print(f"Válasz: {'Igen' if van_hatos else 'Nem'}")

#Első 18-as dobás

print("2. Hanyadik dobás lett először 18?")
elso_tizennyolcas_sorszam = -1
sorszam = 0

for dobas in dobasok:
    sorszam += 1
    if dobas == 18:
        elso_tizennyolcas_sorszam = sorszam
        break

if elso_tizennyolcas_sorszam != -1:
    print(f"Válasz: Az első 18-as dobás a {elso_tizennyolcas_sorszam}. helyen volt.")
else:
    print("Válasz: Nem volt 18-as dobás a listában.")

#Egyesek száma

print("3. Hány darab egyest dobtunk?")
egyesek_szama = 0
for dobas in dobasok:
    if dobas == 1:
        egyesek_szama += 1
print(f"Válasz: {egyesek_szama} darab egyest dobtunk.")

#Tíznél kisebb legnagyobb

print("4. Melyik volt a legnagyobb dobás a 10-nél kisebbek közül, és hányadik dobás volt?")

legnagyobb_tiz_alatt_sorszam = -1
legnagyobb_tiz_alatt_ertek = 9
sorszam_tiz = 0

for dobas_ertek in dobasok:
    sorszam_tiz += 1
    
    if dobas_ertek < 10:
        if dobas_ertek < legnagyobb_tiz_alatt_ertek:
            legnagyobb_tiz_alatt_ertek = dobas_ertek
            legnagyobb_tiz_alatt_sorszam = sorszam_tiz
        if legnagyobb_tiz_alatt_ertek == 10:
            break

if legnagyobb_tiz_alatt_sorszam != -1:
    print(f"Válasz: A legnagyobb 10-nél kisebbek közül a {legnagyobb_tiz_alatt_ertek} volt. Először a {legnagyobb_tiz_alatt_sorszam}. dobás volt.")
else:
    print("Válasz: Nem volt 9-es a listában.")

#Négyesek szorzata

print("5. Mennyi a 4-es dobások szorzata?")
negyesek_szama = 0
for dobas in dobasok:
    if dobas == 4:
        negyesek_szama += 1
        
negyesek_szorzata = negyesek_szama * 4
print(f"Válasz: {negyesek_szama} darab 4-es dobás volt, szorzatuk: {negyesek_szorzata}")
