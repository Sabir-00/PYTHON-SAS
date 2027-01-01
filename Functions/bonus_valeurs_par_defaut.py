def calcul_total(prix, remise = 0, frais = 5):
    if remise > 0:
        total = (prix - ((prix * remise) / 100)) + frais
    elif remise == 0:
        total = prix + frais
    return float(total)

x = calcul_total(200, frais=0)
print(f'{x:.1f}')