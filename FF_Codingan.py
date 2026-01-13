import numpy as np

# =============================
# 1. DATASET
# =============================
data = np.array([
    [1,2,1,2],
    [1,1,2,2],
    [2,2,1,1],
    [2,1,2,1],
    [8,8,9,8],
    [9,8,8,9],
    [8,9,8,8],
    [9,9,9,8],
    [4,5,4,5],
    [5,4,5,4],
    [4,4,5,5],
    [5,5,4,4]
])

# =============================
# 2. PARAMETER (SESUAI PERMINTAAN)
# =============================
alpha = 0.2       # Randomisasi
beta0 = 0.5       # Daya Tarik Awal
gamma = 1.0       # Absorpsi Cahaya (Default 1.0)

# =============================
# 3. INISIALISASI FIREFLY
# =============================
ff1 = np.array([
    [1,2,1,2],   # C1
    [8,8,8,8],   # C2
    [4,5,4,5]    # C3
])

ff2 = np.array([
    [2,1,2,1],   # C1
    [9,9,8,9],   # C2
    [5,4,5,4]    # C3
])

# =============================
# 4. FUNGSI HITUNG SSE
# =============================
def hitung_sse(data, centroids):
    total_sse = 0
    for x in data:
        # Hitung jarak data ke setiap centroid
        jarak = [np.sum((x - c) ** 2) for c in centroids]
        # Ambil jarak terdekat (min) lalu tambahkan ke total
        total_sse += min(jarak)
    return total_sse

# =============================
# 5. PROSES PERBANDINGAN
# =============================
sse_ff1 = hitung_sse(data, ff1)
sse_ff2 = hitung_sse(data, ff2)

print("========================================")
print("      HASIL PERBANDINGAN (BRIGHTNESS)   ")
print("========================================")
print(f"SSE Firefly 1 : {sse_ff1}")
print(f"SSE Firefly 2 : {sse_ff2}")

# Menentukan Winner & Loser
if sse_ff1 < sse_ff2:
    winner = ff1
    loser = ff2
    winner_name = "FF1"
    loser_name = "FF2"
    print(f"\n>>> PEMENANG: {winner_name} (Lebih Terang / Error Lebih Kecil)")
else:
    winner = ff2
    loser = ff1
    winner_name = "FF2"
    loser_name = "FF1"
    print(f"\n>>> PEMENANG: {winner_name} (Lebih Terang / Error Lebih Kecil)")

print("----------------------------------------")

# =============================
# 6. PROSES PERGERAKAN (DENGAN GAMMA)
# =============================
print("      UPDATE POSISI FIREFLY KALAH       ")
print("========================================")
print(f"Parameter Alpha : {alpha}")
print(f"Parameter Beta0 : {beta0}")
print(f"Parameter Gamma : {gamma}")

# A. Hitung Jarak (r) Euclidean antara kedua Firefly
# Kita ratakan (flatten) array 3x4 menjadi 1 baris panjang untuk hitung jarak total
flat_winner = winner.flatten()
flat_loser = loser.flatten()
r = np.linalg.norm(flat_loser - flat_winner)

print(f"\nJarak (r) antar Firefly : {r:.5f}")

# B. Hitung Beta Aktual (Menurun seiring jarak)
# Rumus: beta = beta0 * exp(-gamma * r^2)
beta = beta0 * np.exp(-gamma * (r ** 2))
print(f"Nilai Beta (Setelah kena dampak jarak) : {beta:.10f}")
# Catatan: Jika r besar dan gamma 1, nilai beta bisa jadi sangat kecil.

# C. Update Posisi
# Rumus: Posisi_Baru = Posisi_Lama + Beta*(Beda_Posisi) + Alpha*(Random - 0.5)
rand_vector = np.random.rand(*loser.shape) # Angka acak 0-1
movement = beta * (winner - loser) + alpha * (rand_vector - 0.5)
loser_new = loser + movement

print(f"\nFirefly yang bergerak: {loser_name} (Mendekati {winner_name})")
print("\nPosisi Awal (Sebelum Bergerak):")
print(loser)

print("\nPosisi Baru (Setelah Bergerak):")
print(loser_new)
print("========================================")