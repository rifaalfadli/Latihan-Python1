# ==========================================
# STRUCTURAL PATTERN MATCHING
# (Match Case - Tersedia di Python 3.10+)
# ==========================================

fish = "puff"

# Match case jauh lebih bersih daripada if-elif yang panjang
# Sesuai prinsip: "Beautiful is better than ugly"
print(f"--- Searching for: {fish} ---")

match fish:
    case "puff":
        print("Result: Ms. Puff")
        
    case "crab":
        print("Result: Mr. crab")
        
    case "shark":
        print("Result: Baby Shark")
        
    # Case _: adalah 'wildcard' (default)
    # Berfungsi seperti 'else' jika tidak ada pola yang cocok
    case _:
        print("Result: Species not found in our database")

# --- Contoh Tingkat Lanjut: Multiple Patterns ---
# Kamu bisa menggabungkan beberapa pilihan dalam satu case menggunakan '|' (OR)
fish = "clownfish"

print(f"\n--- Checking special case for: {fish} ---")
match fish:
    case "clownfish" | "tang":
        print("Status: Found in 'Finding Nemo' movie!")
    case _:
        print("Status: Normal fish")