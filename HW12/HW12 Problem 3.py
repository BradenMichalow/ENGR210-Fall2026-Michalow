import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\brade\OneDrive - Saint Francis University\Current Classes\Programming\Homeworks\HW12\Density of water vs temperature.csv')
T_arr = df['Temp (deg-C)'].to_numpy()
D_arr = df['Density (kg/m3)'].to_numpy()

print(df)

n = len(T_arr)
h = []
slope = []

for i in range(n - 1):
    h.append(T_arr[i+1] - T_arr[i])
    slope.append((D_arr[i+1] - D_arr[i]) / h[i])

# Create lists for coefficients
b = [0] * n
c = [0] * (n - 1)

b[0] = slope[0]

# Calculate coefficients 
for i in range(n - 1):

    c[i] = (slope[i] - b[i]) / h[i]

    b[i+1] = b[i] + 2 * c[i] * h[i]

# Create a 1 degree-C temperature grid
Temp_lst = list(range(0, 101))
Density_lst = []

for T in Temp_lst:

    # Find the temperature bracket
    for i in range(n - 1):

        if T_arr[i] <= T <= T_arr[i+1]:

            
            dt = T - T_arr[i]

            D = D_arr[i] + b[i] * dt + c[i] * dt**2

            Density_lst.append(D)

            break

# Plot density vs temperature
plt.plot(Temp_lst, Density_lst, 'b-', label='Quadratic Spline')
plt.plot(T_arr, D_arr, 'ro', label='Original Data')

plt.xlabel('Temperature (deg-C)')
plt.ylabel('Density (kg/m3)')
plt.title('Quadratic Spline: Density vs Temperature')
plt.legend()
plt.grid(True)

plt.show()
