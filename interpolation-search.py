def interpolation_search(data_terurut, nilai_dicari):
    n = len(data_terurut)
    low = 0
    high = n - 1
    
    while low <= high and nilai_dicari >= data_terurut[low] and nilai_dicari <= data_terurut[high]:
        if low == high:
            if data_terurut[low] == nilai_dicari:
                return low  # Ditemukan
            return -1  # Tidak ditemukan
  
        pos = low + int(((high - low) / (data_terurut[high] - data_terurut[low])) * (nilai_dicari - data_terurut[low]))

        # --- Tiga Kasus Hasil Tebakan ---
        
        # 1. Tebakan Tepat (Ditemukan!)
        if data_terurut[pos] == nilai_dicari:
            return pos
            
        # 2. Tebakan Terlalu Kecil (nilai[pos] < target)
        #    Artinya, 'nilai_dicari' pasti ada di sebelah KANAN 'pos'
        elif data_terurut[pos] < nilai_dicari:
            low = pos + 1
            
        # 3. Tebakan Terlalu Besar (nilai[pos] > target)
        #    Artinya, 'nilai_dicari' pasti ada di sebelah KIRI 'pos'
        else: # data_terurut[pos] > nilai_dicari
            high = pos - 1
            
    # Jika loop berhenti (karena 'low' > 'high' atau nilai_dicari
    # di luar rentang), berarti nilai tidak ditemukan.
    return -1

# --- --- --- --- --- --- --- --- --- --- --- --- --- --- ---

### Contoh Penggunaan

# Data WAJIB terurut dan terdistribusi seragam
data_seragam = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Kasus 1: Mencari nilai yang ada di tengah
target1 = 70
index1 = interpolation_search(data_seragam, target1)
print(f"Mencari {target1} dalam {data_seragam}")
print(f"Hasil: Ditemukan di index {index1}" if index1 != -1 else "Hasil: Tidak ditemukan")
print("-" * 20)

# Kasus 2: Mencari nilai yang tidak ada
target2 = 55
index2 = interpolation_search(data_seragam, target2)
print(f"Mencari {target2} dalam {data_seragam}")
print(f"Hasil: Ditemukan di index {index2}" if index2 != -1 else "Hasil: Tidak ditemukan")
print("-" * 20)

# Kasus 3: Mencari nilai di ujung (awal)
target3 = 10
index3 = interpolation_search(data_seragam, target3)
print(f"Mencari {target3} dalam {data_seragam}")
print(f"Hasil: Ditemukan di index {index3}" if index3 != -1 else "Hasil: Tidak ditemukan")
print("-" * 20)

# Kasus 4: Kelemahan Interpolation Search (Data TIDAK seragam)
# Performanya akan sangat buruk, bahkan bisa lebih lambat dari Linear Search (O(n))
data_tidak_seragam = [1, 2, 3, 4, 5, 100, 200, 300, 400, 1000]
target4 = 1000
index4 = interpolation_search(data_tidak_seragam, target4)
print(f"Mencari {target4} dalam {data_tidak_seragam}")
print(f"Hasil: Ditemukan di index {index4}" if index4 != -1 else "Hasil: Tidak ditemukan")