import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import pandas as pd
import os

# 1. Definisi Semesta Pembicaraan
univ_input = np.arange(0, 101, 1)
univ_output = np.arange(0, 401, 1)

# 2. Definisi Variabel Fuzzy (Antecedent & Consequent)
info = ctrl.Antecedent(univ_input, 'Kejelasan Informasi')
syarat = ctrl.Antecedent(univ_input, 'Kejelasan Persyaratan')
petugas = ctrl.Antecedent(univ_input, 'Kemampuan Petugas')
sarpras = ctrl.Antecedent(univ_input, 'Ketersediaan Sarpras')
kepuasan = ctrl.Consequent(univ_output, 'Kepuasan Pelayanan')

# 3. Membership Function untuk Input
for var in [info, syarat, petugas, sarpras]:
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [60, 75, 90])
    var['memuaskan'] = fuzz.trapmf(var.universe, [75, 90, 100, 100])

# 4. Membership Function untuk Output
kepuasan['tidak_memuaskan'] = fuzz.trapmf(kepuasan.universe, [0, 0, 50, 75])
kepuasan['kurang_memuaskan'] = fuzz.trapmf(kepuasan.universe, [50, 75, 100, 150])
kepuasan['cukup_memuaskan'] = fuzz.trapmf(kepuasan.universe, [100, 175, 250, 275])
kepuasan['memuaskan'] = fuzz.trapmf(kepuasan.universe, [250, 275, 325, 350])
kepuasan['sangat_memuaskan'] = fuzz.trapmf(kepuasan.universe, [325, 350, 400, 400])

# Fungsi Helper untuk Mapping Label Excel ke Nama Variabel Fuzzy
def map_label(label):
    if not isinstance(label, str):
        return None
    mapping = {
        'Tidak Memuaskan': 'tidak_memuaskan',
        'Kurang Memuaskan': 'kurang_memuaskan',
        'Cukup Memuaskan': 'cukup_memuaskan',
        'Memuaskan': 'memuaskan',
        'Sangat Memuaskan': 'sangat_memuaskan'
    }
    return mapping.get(label.strip())

# 5. Load Aturan dari Excel Menggunakan Pandas
rules_list = []
nama_file = '81_fuzzy_rules.xlsx'

if not os.path.exists(nama_file):
    print(f"\n[ERROR] File '{nama_file}' tidak ditemukan!")
    exit()

try:
    # Membaca file Excel
    df = pd.read_excel(nama_file)
    
    for index, row in df.iterrows():
        # Mengambil label dari kolom Excel dan mapping ke variabel fuzzy
        r_info = info[map_label(row['Kejelasan Informasi'])]
        r_syarat = syarat[map_label(row['Kejelasan Persyaratan'])]
        r_petugas = petugas[map_label(row['Kemampuan Petugas'])]
        r_sarpras = sarpras[map_label(row['Ketersediaan Sarpras'])]
        r_kepuasan = kepuasan[map_label(row['Kepuasan Pelayanan'])]
        
        # Membuat aturan: IF (A AND B AND C AND D) THEN E
        rule = ctrl.Rule(r_info & r_syarat & r_petugas & r_sarpras, r_kepuasan)
        rules_list.append(rule)

    print(f"\n[INFO] Berhasil memuat {len(rules_list)} aturan dari {nama_file}.")

except Exception as e:
    print(f"[ERROR] Gagal membaca file: {e}")
    exit()

# 6. Sistem Kontrol & Simulasi
kepuasan_ctrl = ctrl.ControlSystem(rules_list)
kepuasan_sim = ctrl.ControlSystemSimulation(kepuasan_ctrl)

# 7. Input Nilai Uji
kepuasan_sim.input['Kejelasan Informasi'] = 80
kepuasan_sim.input['Kejelasan Persyaratan'] = 60
kepuasan_sim.input['Kemampuan Petugas'] = 50
kepuasan_sim.input['Ketersediaan Sarpras'] = 90

print("\n=== HASIL PERHITUNGAN FUZZY ===")
try:
    kepuasan_sim.compute()
    hasil_kepuasan = kepuasan_sim.output['Kepuasan Pelayanan']
    print(f"Nilai Kepuasan Pelayanan : {hasil_kepuasan:.2f}")
    
    # Menampilkan Grafik
    info.view()
    kepuasan.view(sim=kepuasan_sim)
    plt.show()
except Exception as e:
    print(f"ERROR: Defuzzifikasi gagal. Detail: {e}")