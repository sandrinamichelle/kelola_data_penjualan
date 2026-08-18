# Daftar tetap sama urutan dan nama
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

total_semua = sum(jumlah_belanja)
rata_rata = total_semua / len(jumlah_belanja)
jml_utama = 0
jml_setia = 0

print("⚖️ PEMBAGIAN & PERSENTASE KELOMPOK PELANGGAN:")
print("-" * 50)

for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if belanja > rata_rata:
        print(f"⭐ {nama} ({belanja} rb) → PELANGGAN UTAMA")
        jml_utama += 1
    else:
        print(f"💛 {nama} ({belanja} rb) → PELANGGAN SETIA")
        jml_setia += 1

# Hitung persentase masing-masing
persen_utama = (jml_utama / len(daftar_nama)) * 100
persen_setia = (jml_setia / len(daftar_nama)) * 100

print("-" * 50)
print(f"📊 Ringkasan: {jml_utama} orang ({persen_utama:.1f}%) | {jml_setia} orang ({persen_setia:.1f}%)")
print(f"⚖️ Patokan rata-rata belanja: {rata_rata:.1f} ribu rupiah")
