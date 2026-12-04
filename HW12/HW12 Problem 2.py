import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\brade\OneDrive - Saint Francis University\Current Classes\Programming\Homeworks\HW12\DO vs T and salinity.csv')
print(df)

T_arr = df.iloc[:, 0].to_numpy()
DO_arr = df.iloc[:, 1:4].to_numpy()

S_arr = [0, 10, 20]

print(df)

T = float(input("Enter temperature (deg-C): "))
S = float(input("Enter salinity (g/L): "))

# Bracket finder for temp
for i in range(len(T_arr) - 1):
    if T_arr[i] <= T <= T_arr[i+1]:
        T1 = T_arr[i]
        T2 = T_arr[i+1]
        break
    elif T<0 or T>30:
        print("Temperature is outside the data range.")
        exit()

# bracket finder for salinity
for j in range(len(S_arr) - 1):
    if S_arr[j] <= S <= S_arr[j+1]:
        S1 = S_arr[j]
        S2 = S_arr[j+1]
        break
    elif S<0 or S>20:
        print("Salinity is outside the data range.")
        exit()

# Get the four surrounding dissolved oxygen values
DO11 = DO_arr[i, j]
DO21 = DO_arr[i+1, j]
DO12 = DO_arr[i, j+1]
DO22 = DO_arr[i+1, j+1]

# Calculate interpolation fractions
a = (T - T1) / (T2 - T1)
b = (S - S1) / (S2 - S1)

# Perform bi-linear interpolation
DO = (1-a)*(1-b)*DO11 + a*(1-b)*DO21 + (1-a)*b*DO12 + a*b*DO22

print("Estimated dissolved oxygen:", DO, "mg/L")