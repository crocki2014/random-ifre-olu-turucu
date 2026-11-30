import random
karakterler=("+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890")
uzunluk=int(input("Parola kaç karakter olsun?"))
parola=""
for i in range(uzunluk):
    parola+=random.choice(karakterler)
print("Parola:",parola)
