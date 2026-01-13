import numpy as np

# =============================
# DATASET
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
# INISIALISASI FIREFLY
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
# FUNGSI HITUNG SSE (Brightness)
# =============================
def hitung_sse(data, centroids):
    total_sse = 0
    for x in data:
        jarak = [np.sum((x - c) ** 2) for c in centroids]
        total_sse += min(jarak)
    return total_sse

# =============================
# PROSES PERHITUNGAN
# =============================
sse_ff1 = hitung_sse(data, ff1)
sse_ff2 = hitung_sse(data, ff2)

# =============================
# OUTPUT + KESIMPULAN
# =============================
print("========================================")
print("      PERBANDINGAN BRIGHTNESS FIREFLY    ")
print("========================================")
print(f"Nilai SSE Firefly 1 = {sse_ff1}")
print(f"Nilai SSE Firefly 2 = {sse_ff2}")
print("----------------------------------------")

if sse_ff1 < sse_ff2:
    print("Berdasarkan perbandingan nilai SSE (brightness),")
    print("dan sesuai dengan rumus Firefly Algorithm dimana")
    print("semakin kecil nilai SSE maka semakin terang firefly,")
    print("maka dapat disimpulkan bahwa firefly terbaik adalah:\n")
    print(">>> FIREFLY TERBAIK : FF1 <<<")
    print("FF1 dipilih karena memiliki kesalahan klustering paling kecil,")
    print("sehingga centroid yang dihasilkan lebih optimal.")
else:
    print("Berdasarkan perbandingan nilai SSE (brightness),")
    print("dan sesuai dengan rumus Firefly Algorithm dimana")
    print("semakin kecil nilai SSE maka semakin terang firefly,")
    print("maka dapat disimpulkan bahwa firefly terbaik adalah:\n")
    print(">>> FIREFLY TERBAIK : FF2 <<<")
    print("FF2 dipilih karena memiliki kesalahan klustering paling kecil,")
    print("sehingga centroid yang dihasilkan lebih optimal.")

print("========================================")