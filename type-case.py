# ==========================================
# TYPE CASTING (Konversi Tipe Data) - Python
# ==========================================

# ------------------------------------------
# 1. String -> Integer
# ------------------------------------------
total = "100"  # tipe data string
print(int(total) + 50)  # dikonversi ke int agar bisa dijumlahkan


# ------------------------------------------
# 2. Integer -> String
# ------------------------------------------
pizza = 8  # tipe data integer
print(str(pizza) + "abc")  # dikonversi ke string agar bisa digabung dengan teks


# ------------------------------------------
# 3. List -> String
# ------------------------------------------
sneakers = ["Adidas", "Nike", "Puma"]

print(sneakers[0])          # Mengakses elemen pertama dari list
print(str(sneakers)[0])     # List diubah ke string, lalu ambil karakter pertama


# ------------------------------------------
# 4. Float -> Integer
# (bagian desimal akan dibuang)
# ------------------------------------------
price = 19.99
print(int(price))  # hasil: 19


# ------------------------------------------
# 5. Integer -> Float
# ------------------------------------------
quantity = 5
print(float(quantity))  # hasil: 5.0


# ------------------------------------------
# 6. String -> Float
# ------------------------------------------
rating = "4.5"
print(float(rating) + 0.5)


# ------------------------------------------
# 7. Tuple -> List
# ------------------------------------------
numbers_tuple = (1, 2, 3)
numbers_list = list(numbers_tuple)
print(numbers_list)


# ------------------------------------------
# 8. List -> Tuple
# ------------------------------------------
colors_list = ["red", "green", "blue"]
colors_tuple = tuple(colors_list)
print(colors_tuple)


# ------------------------------------------
# 9. List -> Set
# (menghapus data duplikat)
# ------------------------------------------
duplicate_numbers = [1, 2, 2, 3, 3, 4]
unique_numbers = set(duplicate_numbers)
print(unique_numbers)


# ------------------------------------------
# 10. String -> List
# (string akan dipecah menjadi karakter)
# ------------------------------------------
word = "cat"
print(list(word))  # ['c', 'a', 't']


# ------------------------------------------
# 11. Integer -> Complex
# ------------------------------------------
real_number = 7
complex_number = complex(real_number)
print(complex_number)  # (7+0j)


# ------------------------------------------
# 12. Dua Angka -> Complex (real + imaginary)
# ------------------------------------------
complex_full = complex(2, 3)
print(complex_full)  # (2+3j)