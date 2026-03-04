# ==========================================
# COMPARISON & LOGICAL OPERATORS
# ==========================================

# 1. Comparison Operators (Operator Perbandingan)
# Digunakan untuk membandingkan dua nilai, hasilnya adalah Boolean (True/False)
x, y = 10, 20

print("--- Comparison Operators ---")
if x == 10:
    print("Check == : x is 10")

if x <= 15:
    print("Check <= : x is less than or equal to 15")

if y >= 15:
    print("Check >= : y is greater than or equal to 15")

if x != y:
    print("Check != : x is not equal to y")


# 2. Logical Operators (and, or, not)
# Digunakan untuk menggabungkan beberapa kondisi
a, b = True, False

print("\n--- Logical Operators ---")

# and: True jika KEDUANYA True
if a and b:
    print("and: a and b are both True")

# or: True jika SALAH SATU True
if a or b:
    print("or : a or b is True (one of them is True)")

# not: Membalikkan nilai (True jadi False, vice versa)
if not b:
    print("not: b is False, so 'not b' is True")


# 3. Identity Operator (is)
# Operator "is" digunakan untuk memeriksa apakah dua variabel
# merujuk ke objek yang sama di memori (bukan hanya nilainya sama)
a = True

if a is True:
    print("is : a is True")


# Mengecek apakah sebuah variabel bernilai truthy atau falsy
# Dalam Python, kita bisa langsung menuliskan:
# if d:
# untuk mengecek apakah d tidak kosong / tidak False / tidak None
d = "test"

if d:
    print("d is also True")


# 4. Kombinasi Logika & Prioritas (Precedence)
# Sesuai prinsip: "Explicit is better than implicit"
# Gunakan kurung () untuk memperjelas urutan logika yang dieksekusi
c = 10

print("\n--- Complex Logic ---")
if (a and b) or c == 10:
    print("Result: Either (a & b) is True, or c is 10")