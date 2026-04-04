import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

univ_barang = np.arange(0, 101, 1)
univ_permintaan = np.arange(0, 301, 1)
univ_harga = np.arange(0, 11, 0.1)      # Skala 1 : 10.000
univ_profit = np.arange(0, 4.1, 0.1)    # Skala 1 : 1.000.000
univ_stok = np.arange(0, 11, 0.1)       # Skala 1 : 100

barang = ctrl.Antecedent(univ_barang, 'Barang Terjual')
permintaan = ctrl.Antecedent(univ_permintaan, 'Permintaan')
harga = ctrl.Antecedent(univ_harga, 'Harga per Item')
profit = ctrl.Antecedent(univ_profit, 'Profit')
stok = ctrl.Consequent(univ_stok, 'Stok Makanan')

barang['rendah'] = fuzz.trimf(barang.universe, [0, 0, 40])
barang['sedang'] = fuzz.trimf(barang.universe, [30, 50, 70])
barang['tinggi'] = fuzz.trimf(barang.universe, [60, 100, 100])

permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [200, 300, 300])

harga['murah'] = fuzz.trimf(harga.universe, [0, 0, 4])
harga['sedang'] = fuzz.trimf(harga.universe, [3, 5, 8])
harga['mahal'] = fuzz.trimf(harga.universe, [6, 10, 10])

profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 1])
profit['sedang'] = fuzz.trimf(profit.universe, [1, 2, 2.5])
profit['tinggi'] = fuzz.trapmf(profit.universe, [1.5, 2.5, 4, 4])

stok['sedang'] = fuzz.trimf(stok.universe, [1, 5, 9])
stok['banyak'] = fuzz.trimf(stok.universe, [6, 10, 10])

rule1 = ctrl.Rule(barang['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(barang['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(barang['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(barang['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(barang['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(barang['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
stok_simulasi = ctrl.ControlSystemSimulation(stok_ctrl)

stok_simulasi.input['Barang Terjual'] = 80
stok_simulasi.input['Permintaan'] = 255
stok_simulasi.input['Harga per Item'] = 25000 / 10000     # Dikonversi ke skala grafik -> 2.5
stok_simulasi.input['Profit'] = 3500000 / 1000000         # Dikonversi ke skala grafik -> 3.5

stok_simulasi.compute()

hasil_stok_skala = stok_simulasi.output['Stok Makanan']
hasil_stok_aktual = hasil_stok_skala * 100 # Mengembalikan ke skala sebenarnya

print("=== HASIL PERHITUNGAN FUZZY ===")
print(f"Nilai Output Fuzzy (Centroid pada Skala 0-10) : {hasil_stok_skala:.3f}")
print(f"Persediaan Stok Makanan yang optimal (Unit)   : {hasil_stok_aktual:.0f} unit")

barang.view()
permintaan.view()
harga.view()
profit.view()
stok.view(sim=stok_simulasi)

plt.show()