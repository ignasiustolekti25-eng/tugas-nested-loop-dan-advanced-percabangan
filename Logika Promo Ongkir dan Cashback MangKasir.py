def hitung_transaksi(total_belanja, ongkir, status_member_premium, hari):
 1. Perhitungan Potongan Ongkir
    if total_belanja >= 400000:
        potongan_ongkir = ongkir * 1.0
    elif total_belanja >= 250000:
        potongan_ongkir = ongkir * 0.75
    elif total_belanja >= 150000:
        potongan_ongkir = ongkir * 0.50
    else:
        potongan_ongkir = 0
    
    biaya_ongkir_akhir = ongkir - potongan_ongkir

 2. Perhitungan Persentase Cashback Dasar
    if total_belanja >= 300000:
        persen_cashback = 0.10
    elif total_belanja >= 200000:
        persen_cashback = 0.07
    elif total_belanja >= 100000:
        persen_cashback = 0.05
    else:
        persen_cashback = 0

 3. Penambahan Cashback (Aturan Tambahan)
    if status_member_premium:
        persen_cashback += 0.05
    
    if hari.lower() == "sabtu":
        persen_cashback += 0.03

4. Batasan Maksimal Cashback
    if persen_cashback > 0.15:
        persen_cashback = 0.15
        
    jumlah_cashback = total_belanja * persen_cashback

    return {
        "potongan_ongkir": potongan_ongkir,
        "biaya_ongkir_akhir": biaya_ongkir_akhir,
        "persen_cashback_akhir": persen_cashback * 100,
        "jumlah_cashback": jumlah_cashback
    }