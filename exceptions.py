# ==========================================
# EXCEPTION HANDLING (TRY-EXCEPT-ELSE-FINALLY)
# ==========================================

# Sesuai Learning Goal: Menulis kode yang efisien dan maintainable

def divide(x, y):
    """
    Fungsi untuk mendemonstrasikan penanganan error (Exception Handling).
    Sesuai dengan logika pada gambar materi terakhir.
    """
    print(f"\n--- Mencoba membagi {x} dengan {y} ---")
    
    try:
        # Mencoba menjalankan blok kode yang berisiko error
        result = x / y
        
    except ZeroDivisionError:
        # Menangkap error spesifik: Pembagian dengan nol
        print("❌ Error: Dividing by zero is not allowed.")
        
    except Exception as e:
        # Menangkap error lainnya secara umum
        # 'e' menampung pesan kesalahan agar error tidak pass silently
        print(f"⚠️ Terjadi kesalahan tidak terduga: {e}")
        
    else:
        # Dijalankan HANYA JIKA tidak ada error di blok try
        print(f"✅ The result is: {result}")
        
    finally:
        # Selalu dijalankan di akhir, baik ada error maupun tidak
        print("Executing the final clause.")

# --- Eksekusi Fungsi (Testing) ---
divide(10, 2)  # Case: Berhasil
divide(10, 0)  # Case: ZeroDivisionError

# --- Contoh Kasus Riil: Validasi Input & Type Casting ---
# Menghubungkan materi Type Casting dengan Exception Handling
print("\n--- Contoh Validasi Input Angka ---")
user_input = "abc"

try:
    # Mencoba mengubah string ke integer (Type Casting)
    value = int(user_input)
    print(f"Berhasil konversi: {value}")
except ValueError:
    # Menangkap error jika input bukan angka
    print(f"❌ Kesalahan Tipe: '{user_input}' bukan merupakan angka yang valid!")