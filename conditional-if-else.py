# ==========================================
# CONTROL FLOW (IF, ELIF, ELSE)
# ==========================================

animal = "cat"

# 1. Struktur Standar (Kondisi Bertingkat)
# Menggunakan if, elif (else if), dan else sebagai penutup jika tidak ada yang cocok
print("--- Standard If-Elif-Else ---")
if animal == "cat":
    print("This is a cat")
elif animal == "dog":
    print("This is a dog")
elif animal == "fish":
    print("This is a fish")
else:
    print("Animal not found")

# 2. Short Hand If Else (Ternary Operator)
# Digunakan untuk logika sederhana agar kode lebih ringkas (Simple is better than complex)
print("\n--- Short Hand & Ternary Operator ---")

# Menjalankan fungsi print secara langsung
print("This is a cat") if animal == "cat" else print("This is not a cat")

# Menyimpan nilai ke dalam variabel berdasarkan kondisi
# Ini sangat sering digunakan dalam pemrograman profesional
animal_sound = "meow" if animal == "cat" else "bark"
print(f"The sound of the animal is: {animal_sound}")

# Nested Ternary (Ternary Bersarang): 
# Hati-hati, ini bisa jadi sulit dibaca jika terlalu panjang (Complex is better than complicated)
print("This is a cat") if animal == "cat" else \
print("This is a dog") if animal == "dog" else \
print("This is not a cat or dog.")

# 3. One-Liner If (Tanpa Else)
# Hanya gunakan jika tindakannya sangat singkat
if animal == "cat": print("This is a cat (One-Liner)")

# 4. Ekspresi Boolean (Logika Perbandingan)
# Memeriksa kebenaran kondisi secara langsung (menghasilkan True atau False)
is_fish = animal == "fish"
print(f"\nIs this animal a fish? {is_fish}")
