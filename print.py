# ======= DASAR PRINT =======
print("Hello World!")               # Mencetak string/teks
print(5)                            # Mencetak angka (integer)
print("Hello", "World", 123)        # Mencetak banyak argumen (dipisahkan spasi secara default)
print("5 + 2 equal to", 5 + 2)      # Mencetak teks dan hasil operasi matematika

# ======= PRINT FORMATTING (f-string) =======
# Cara modern dan paling efisien (Pythonic) untuk menggabungkan teks dan variabel/logika
print(f"Hello, {2 + 3}") 
print(f"10 - 2 equal to {10 - 2}")

# ======= ADVANCED PRINT PARAMETERS =======
# sep: menentukan karakter pemisah antar kata (defaultnya spasi)
# end: menentukan karakter di akhir baris (defaultnya baris baru/enter)
print("Hello", "World", end="!\n", sep="-")