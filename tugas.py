# Import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Variabel Fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# Himpunan Fuzzy

# Suhu

suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 10, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 35, 40])

# Kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 25, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [60, 80, 100])

# Kecepatan Kipas
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [0, 25, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat'] = fuzz.trimf(kecepatan.universe, [60, 80, 100])

# 3. Aturan Fuzzy
rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan['lambat'])
rule2 = ctrl.Rule(suhu['normal'] | kelembapan['sedang'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['panas'] | kelembapan['lembap'], kecepatan['cepat'])

# Sistem Kontrol
engine = ctrl.ControlSystem([rule1, rule2, rule3])
system = ctrl.ControlSystemSimulation(engine)

# Input Nilai
system.input['suhu'] = 30
system.input['kelembapan'] = 70

# Proses
system.compute()

# Output
print("Kecepatan kipas:", system.output['kecepatan'])

# Visualisasi
suhu.view()
kelembapan.view()
kecepatan.view(sim=system)

plt.show(block=True)

input("Tekan Enter untuk keluar...")