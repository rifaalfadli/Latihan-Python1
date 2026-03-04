# =======================================================================================================
# LIST COMPREHENSIONS
# List comprehension adalah cara cepat membuat list baru dari list lama dengan kondisi atau perubahan.
# =======================================================================================================

animals = ["bird", "fish", "cat", "turtle", "dog", "turtle"]

# 1. Cara Standar (Manual)
# Biasanya membutuhkan 3 baris: buat list kosong, loop, lalu append.
turtles_manual = []
for animal in animals:
    if animal == "turtle":
        turtles_manual.append(animal)

# 2. Cara List Comprehension (Pythonic)
# Format: [ekspresi for item in iterable if kondisi]
# Lebih ringkas dan sering kali lebih cepat secara performa.
turtles = [animal for animal in animals if animal == "turtle"]

print("--- Filter Results ---")
print(f"Original List : {animals}")
print(f"Filtered (Turtles only): {turtles}")

# 3. Contoh Transformasi (Mengubah Huruf)
# Selain memfilter, kita juga bisa mengubah datanya (misal: Capitalize)
shouting_animals = [animal.upper() for animal in animals]

print("\n--- Transformation Results ---")
print(f"Shouting Animals: {shouting_animals}")

# 4. Contoh Kombinasi: Filter & Transformasi
# Ambil hewan yang bukan 'bird', lalu jadikan huruf kapital di awal.
filtered_and_fixed = [a.capitalize() for a in animals if a != "bird"]

print("\n--- Filtered & Transformed ---")
print(f"Result: {filtered_and_fixed}")