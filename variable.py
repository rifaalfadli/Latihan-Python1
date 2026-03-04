# ==========================================
# VARIABLE & DYNAMIC TYPING
# ==========================================

# 1. Inisialisasi Variabel (Assignment)
# Python menentukan tipe data secara otomatis (Dynamic Typing)
food_1 = "Sate"
food_2 = "Pizza"
price_total = 100

print("--- Data Awal ---")
print(f"Menu 1: {food_1}")
print(f"Menu 2: {food_2}")
print(f"Total Harga: {price_total}")

# 2. Re-assignment (Mengubah isi & tipe data)
# Di Python, variabel yang sama bisa berganti tipe data di tengah jalan
price_total = "100 rupiah"  # Berubah dari Integer ke String
food_1 = 50                # Berubah dari String ke Integer
food_2 = 100               # Berubah dari String ke Integer

print("\n--- Setelah Perubahan (Dynamic Typing) ---")
print(f"Keterangan Harga: {price_total}")
print(f"Jumlah Pizza: {food_2}")
print(f"Jumlah Sate: {food_1}")

# 3. Menggunakan f-String untuk Kalimat Kompleks
# Ini adalah cara yang efisien dan mudah dipelihara
summary_statement = f"There are {food_2} slices of pizza and {food_1} skewers of sate."

print("\n--- Summary ---")
print(summary_statement)