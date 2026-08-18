# Daftar yang masih berantakan ada nama berulang
daftar_nama = ["Andrew", "Budi", "Andrew", "Clara", "Luis", "Diana"]

# Buang yang ganda lalu urutkan rapi dari A ke Z
nama_bersih = sorted(list(set(daftar_nama)))

print("✅ Daftar bersih & terurut:")
print(nama_bersih)
print(f"📊 Jumlah nama unik: {len(nama_bersih)} orang")

