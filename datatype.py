# ==========================================
# CORE DATA STRUCTURES & TYPES
# ==========================================

# 1. Tipe Data Dasar (Primitive)
my_int = 42                 # Integer: Bilangan bulat
my_float = 3.14             # Float: Bilangan desimal
my_string = "Hello Python"  # String: Teks
my_boolean = True           # Boolean: Nilai kebenaran (True/False)

# 2. Tipe Data Koleksi (Non-Primitive)
# List: Terurut, bisa diubah (mutable), menampung berbagai tipe data
my_list = [1, 2, 3, "Python", 4.5]

# Tuple: Terurut, TIDAK bisa diubah (immutable)
my_tuple = (10, 20, 30)

# Dictionary: Pasangan Key-Value (seperti kamus/database)
my_dict = {"name": "Rifa", "age": 20}

# Set: Kumpulan unik, tidak terurut, otomatis menghapus duplikat
my_set = {1, 2, 3, 3, 4}

# --- Menampilkan Nilai & Tipe Data ---
print("Integer:", my_int, "Type:", type(my_int))
print("Float:", my_float, "Type:", type(my_float))
print("String:", my_string, "Type:", type(my_string))
print("Boolean:", my_boolean, "Type:", type(my_boolean))
print("List:", my_list, "Type:", type(my_list))
print("Tuple:", my_tuple, "Type:", type(my_tuple))
print("Dictionary:", my_dict, "Type:", type(my_dict))
print("Set:", my_set, "Type:", type(my_set))

# 3. Demonstrasi Dynamic Typing (PENTING!)
# Di Python, variabel bisa berubah tipe datanya kapan saja (Re-assignment)
print("\n--- Efek Dynamic Typing ---")
my_boolean = "false" # Awalnya Boolean True, sekarang menjadi String "false"
print(f"Nilai baru: {my_boolean} | Tipe data sekarang: {type(my_boolean)}")