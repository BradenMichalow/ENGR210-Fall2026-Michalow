
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline

df = pd.read_csv(r'C:\Users\brade\OneDrive - Saint Francis University\Current Classes\Programming\Homeworks\HW12\Density of water vs temperature.csv')
T_arr = df['Temp (deg-C)'].to_numpy()
D_arr = df['Density (kg/m3)'].to_numpy()

print(df)
Temp_lst = np.arange(0, 101, 1)

# calc splines
# Not-a-knot
spline1 = CubicSpline(T_arr, D_arr, bc_type='not-a-knot')
D_notaknot = spline1(Temp_lst)

# Natural
spline2 = CubicSpline(T_arr, D_arr, bc_type='natural')
D_natural = spline2(Temp_lst)

# Clamped
spline3 = CubicSpline(T_arr, D_arr, bc_type='clamped')
D_clamped = spline3(Temp_lst)

plt.plot(Temp_lst, D_notaknot, label='Not-a-knot',linestyle='--')
plt.plot(Temp_lst, D_natural, label='Natural', linestyle=':')
plt.plot(Temp_lst, D_clamped, label='Clamped', linestyle='-.')

plt.plot(T_arr, D_arr, 'ko', label='Original Data', )
plt.xlabel('Temperature (deg-C)')
plt.ylabel('Density (kg/m3)')
plt.title('Cubic Spline: Density vs Temperature')

plt.legend()
plt.grid(True)

plt.show()
