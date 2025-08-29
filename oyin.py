import random

random_raqam = random.randint(1, 100)
kiritilgan_raqam = int(input("raqamni toping : "))

while random_raqam != kiritilgan_raqam:
    print("Notogri raqam")
    kiritilgan_raqam = int(input("Raqamni toping :"))

print ("Raqamni toptiz")