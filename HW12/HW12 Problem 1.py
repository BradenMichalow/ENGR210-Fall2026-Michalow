import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\brade\OneDrive - Saint Francis University\Current Classes\Programming\Homeworks\HW12\Density of water vs temperature.csv')
T_arr = df['Temp (deg-C)'].to_numpy()
D_arr = df['Density (kg/m3)'].to_numpy()

print(df)

Temp_lst = []
Density_lst = []

# Temp from 0-100
for T in range(0, 101):

    for i in range(len(T_arr) - 1): # find brackets

        if T_arr[i] <= T <= T_arr[i+1]:

            # Get current values
            T1 = T_arr[i]
            T2 = T_arr[i+1]
            D1 = D_arr[i]
            D2 = D_arr[i+1]

            D = D1 + (T - T1) * (D2 - D1) / (T2 - T1)
            Temp_lst.append(T)
            Density_lst.append(D)

            break


# Plot density vs temperature
plt.plot(Temp_lst, Density_lst, 'b-', label='Calculated Density')
plt.plot(T_arr, D_arr, 'ro', label='Original Data')

plt.xlabel('Temperature (deg-C)')
plt.ylabel('Density (kg/m3)')
plt.title('Density of Water vs Temperature')
plt.legend()
plt.grid(True)

plt.show()