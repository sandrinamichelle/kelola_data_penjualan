# Daftar nama & belanja tetap sama urutan awal
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Gabungkan dulu jadi pasangan nama & belanja
pasangan = list(zip(daftar_nama, jumlah_belanja))

# Urutkan dari angka belanja TERBESAR ke TERKECIL
urut_terbanyak = sorted(pasangan, key=lambda item: item[1], reverse=True)

print("🏆 PERINGKAT BELANJA DARI TERBANYAK:")
print("-" * 40)
for nomor, (nama, belanja) in enumerate(urut_terbanyak, start=1):
    print(f"{nomor}. {nama} ➡️ Belanja: {belanja}")
