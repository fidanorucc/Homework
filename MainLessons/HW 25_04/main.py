print("AI Profil Yaradıcısı")

name = input("Ad: ")
age = input("Yaş: ")
profession = input("Peşə: ")
language = input("Sevimli proqramlaşdırma dili: ")
hours = input("Gündəlik kod yazma saatı: ")
temp = input("AI temperature tərcihi: ")

print(type(name))
print(type(age))
print(type(profession))
print(type(language))
print(type(hours))

print(f"Ad: {name}")
print(f"Yas: {age}")
print(f"Peşə: {profession}")

print("İş Parametrləri:")

print(f"- Sevimli dil: {language}")
print(f"- Gündəlik kod saatı: {hours} saat")
print(f"- AI temperature: {float(temp)} (2 onluqla)")
print(f"Həftəlik kod saatı: {int(hours)*7} saat")
print(f"5 il sonra yaş: {int(age)+5}")

