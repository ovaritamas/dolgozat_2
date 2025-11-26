import random
dobasok_szama = 100
dobasok = [random.randint(1, 21) for i in range (dobasok_szama)]
print(f"A dobások számai: {dobasok}")

print("4. Melyik volt a legnagyobb dobás a 10-nél kisebbek közül, és hányadik dobás volt?")

legnagyobb_tiz_alatt_sorszam = -1
legnagyobb_tiz_alatt_ertek = 9
sorszam_tiz = 0

for dobas_ertek in dobasok:
    sorszam_tiz += 1
    
    if dobas_ertek > 10:
        if dobas_ertek < legnagyobb_tiz_alatt_ertek:
            legnagyobb_tiz_alatt_ertek = dobas_ertek
            legnagyobb_tiz_alatt_sorszam = sorszam_tiz
            break

if legnagyobb_tiz_alatt_sorszam != -1:
    print(f"Válasz: A legnagyobb 10-nél kisebbek közül a {legnagyobb_tiz_alatt_ertek} volt. Először a {legnagyobb_tiz_alatt_sorszam}. dobás volt.")
else:
    print("Válasz: Nem volt 9-es a listában.")
