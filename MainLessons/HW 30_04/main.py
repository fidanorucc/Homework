subject = input("Enter your subject: ").lower()

if "faktura" in subject or "ödenis" in subject or "hesab" in subject:
    category = "Maliyyə"
elif "xeta" in subject or "problem" in subject or "islemir" in subject:
    category = "Texniki Dəstək"
elif "sifaris" in subject and len(subject) >= 10:
    category = "Sifarişlər"
else:
    category = "Ümumi"


if "tecili" in subject or "acil" in subject:
    category += " [Prioritet]"

print(f"Kateqoriya : {category}")