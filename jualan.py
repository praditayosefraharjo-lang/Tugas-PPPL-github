#       membuat program jualan 

# jika pembelian sebanyak Rp500.000 atau lebih dapat diskon 18% 
# jika pembelian sebanyak Rp250.000 atau lebih dapat diskon 10%
# jika kurang dari Rp250.000 maka tidak dapat diskon

def hitung(total_belanja):
    Diskon = 0
    presentasi_diskon = 0

    if total_belanja >= 500000:
        Diskon = 0.18 * total_belanja
        presentasi_diskon = 18
    elif total_belanja >= 250000:
        Diskon = 0.10 * total_belanja
        presentasi_diskon = 10
    
    harga_setelah_diskon = total_belanja - Diskon
    return harga_setelah_diskon, Diskon, presentasi_diskon

# program untuk input
total =float(input("masukan harga belanjaan anda =   "))

# kembalikan fungsi
hargafinal, Diskon, presentasi_diskon = hitung(total)

#hasil dari perhitungan 
print("===============================================")
print("===============================================")
print("=============    ALFAMART    ==================")
print(f"total belanja =Rp     {total}                   ")
print(f"Diskon {presentasi_diskon} %  =Rp {Diskon}        ")
print(f"total diskon  =Rp {hargafinal}                  ")
