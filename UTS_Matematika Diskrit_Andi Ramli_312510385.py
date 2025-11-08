# ============================================
# UTS Matematika Diskrit - Andi Ramli
# Pembuktian: Jika n genap, maka n² genap
# Metode: Langsung, Tabel Kebenaran, Kontradiksi, Induksi
# ============================================
print("""
Nama    : Andi Ramli Hidayat
NIM     : 312510385
Kelas   : TI.25 C.5
Tugas   : UTS Matematika Diskrit
""")

# Fungsi bantu untuk cek bilangan genap
def is_even(n):
    return n % 2 == 0
# --------------------------------------------------
# 1. Pembuktian Langsung
# --------------------------------------------------
def pembuktian_langsung():
    print("=== Pembuktian Langsung ===")
    for n in range(1, 11):
        if is_even(n):
            n_squared = n ** 2
            print(f"n = {n}, n² = {n_squared}, genap? {is_even(n_squared)}")
        else:
            print(f"n = {n} bukan genap → tidak diuji")
    print()
# --------------------------------------------------
# 2. Pembuktian dengan Tabel Kebenaran
# --------------------------------------------------
def tabel_kebenaran():
    print("=== Tabel Kebenaran (P → Q) ===")
    print("n | P: n genap | Q: n² genap | P → Q")
    print("-" * 35)
    for n in range(1, 11):
        P = is_even(n)
        Q = is_even(n ** 2)
        implication = (not P) or Q  # logika P → Q
        print(f"{n:2} | {str(P):^10} | {str(Q):^11} | {str(implication):^7}")
    print()
# --------------------------------------------------
# 3. Pembuktian dengan Kontradiksi
# --------------------------------------------------
def pembuktian_kontradiksi():
    print("=== Pembuktian dengan Kontradiksi ===")
    # Asumsikan: n genap tapi n² ganjil → kontradiksi
    for n in range(2, 101, 2):  # hanya bilangan genap
        if (n ** 2) % 2 != 0:  # jika n² ganjil
            print(f"Kontradiksi ditemukan: n = {n}, n² = {n**2}")
            return False
    print("Tidak ada kontradiksi ditemukan → pernyataan benar.")
    print()
    return True

# --------------------------------------------------
# 4. Pembuktian dengan Induksi Matematika (simulasi)
# --------------------------------------------------
def pembuktian_induksi(k_max):
    print("=== Pembuktian dengan Induksi Matematika ===")
    print(f"Uji dari k = 1 sampai k = {k_max}")
    for k in range(1, k_max + 1):
        n = 2 * k
        n_squared = n ** 2
        if n_squared % 2 != 0:
            print(f"Gagal pada k = {k}, n = {n}, n² = {n_squared}")
            return False
        else:
            print(f"k = {k}, n = {n}, n² = {n_squared} → genap ✅")
    print("Induksi berhasil untuk semua k.")
    print()
    return True

# --------------------------------------------------
# Eksekusi semua metode
# --------------------------------------------------
if __name__ == "__main__":
    print('-----------------------------------------')
    print('-----------------------------------------')
    pembuktian_langsung()
    print('-----------------------------------------')
    print('-----------------------------------------')
    tabel_kebenaran()
    print('-----------------------------------------')
    print('-----------------------------------------')
    pembuktian_kontradiksi()
    print('-----------------------------------------')
    print('-----------------------------------------')
    pembuktian_induksi(10)
    print('-----------------------------------------')
    print('-----------------------------------------')
