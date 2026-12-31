def prix_course(compteur, heure):
    if heure < 6 or heure >= 20:
        return float(compteur) * 1.5
    elif heure > 5 or heure < 20:
        return float(compteur)
    
assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0