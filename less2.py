nama = "wildan"
nim = "25091397011"
kelas = "2025A"

nilai_kuliah = {
    "Matematika Komputasi": 88,
    "Jaringan Komputer": 76,
    "Alpro": 91,
    "Agama Islam 2": 72,
    "PMPB": 85
}
nilai_lama = nilai_kuliah.pop("Agama Islam 2")
nilai_kuliah["Bahasa Pemrograman"] = nilai_lama

def tentukan_nilai(nilai):
    if nilai < 75:          
        return "Remedial"
    elif nilai <= 82:      
        return "C"
    elif nilai <= 89:      
        return "B"
    else:                   
        return "A"
print(f"Nama  : {nama}")
print(f"NIM   : {nim}")
print(f"Kelas : {kelas}")
print("--------------------")

print(f"List Matkul = {list(nilai_kuliah.keys())}")
print("-----------------------------------------")

print("Hasil Penilaian Mata Kuliah:")
# Looping untuk memeriksa setiap matkul dan nilai satu per satu
for matkul, nilai in nilai_kuliah.items():

    nilai = tentukan_nilai(nilai)
    print(f"Nilai {matkul} = {nilai}")