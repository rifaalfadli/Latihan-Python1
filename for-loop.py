# ==========================================
# FOR LOOPS & ITERATION
# ==========================================

# 1. Iterasi Dasar pada List
# Mengambil setiap elemen secara langsung (Simple is better than complex)
fruits = ["apple", "banana", "melon"]

print("--- Dasar For Loop ---")
for fruit in fruits:
    print(f"I like {fruit}")

# 2. Iterasi dengan Indeks (enumerate)
# Digunakan jika kamu butuh posisi/urutan dari item tersebut
# Sangat Pythonic dibandingkan menggunakan range(len(fruits))
print("\n--- For Loop dengan Enumerate ---")
for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")

# 3. Penggunaan range()
# Menghasilkan urutan angka secara otomatis
# Format: range(start, stop_before)
print("\n--- Range (1 sampai 10) ---")
for number in range(1, 11):
    # print dengan end=" " agar hasil menyamping, tidak memenuhi terminal
    print(number, end=" ")
print() # Menambah baris baru di akhir

# 4. Contoh Kasus: List of Numbers
print("\n--- Kuadrat Angka (1-5) ---")
for n in range(1, 6):
    print(f"Angka {n} kuadrat adalah {n**2}")