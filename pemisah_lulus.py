# Daftar nilai ujian
nilai_semua = [60, 78, 55, 82, 90, 48, 70, 65, 85]

# Tetapkan batas nilai lulus minimal 60
batas_lulus = 60

# Ambil hanya yang memenuhi syarat di atas atau sama dengan batas
nilai_lulus = [n for n in nilai_semua if n >= batas_lulus]
nilai_tidak_lulus = [n for n in nilai_semua if n < batas_lulus]

# Tampilkan hasil terpisah jelas
print("🎓 Nilai yang LULUS ujian:")
print(nilai_lulus)
print(f"Jumlah yang lulus: {len(nilai_lulus)} orang")

print("\n📝 Nilai yang BELUM lulus:")
print(nilai_tidak_lulus)
print(f"Jumlah yang belum lulus: {len(nilai_tidak_lulus)} orang")
