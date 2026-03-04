# ==========================================
# WHILE LOOP (CONDITIONAL ITERATION)
# ==========================================

# Inisialisasi variabel kontrol
# Sesuai prinsip: "Explicit is better than implicit"
count = 0

print("--- Standard While Loop ---")

# Perulangan berjalan selama kondisi 'count < 10' bernilai True
while count < 10:
    print(f"Iteration number: {count}")
    
    # Increment (Sangat penting agar tidak terjadi infinite loop)
    count += 1

print("Loop finished!")
