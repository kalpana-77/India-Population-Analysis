import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\DELL\Downloads\1.1 - India_Historical_Population_Density_Data.csv"
data = pd.read_csv(file_path)


print("Dataset Columns:", data.columns)
print(data.head())

data.rename(columns={'year': 'Year', 
                     'Population_Density': 'Density'}, inplace=True)

plt.figure(figsize=(10,6))

if 'Population' in data.columns:
    plt.bar(data['Year'], data['Population'], color='skyblue', label='Population')
else:
    plt.bar(data['Year'], data['Density'], color='lightblue', label='Density (people per sq km)')


plt.twinx()
plt.plot(data['Year'], data['Density'], marker='o', color='orange', label='Density')

plt.title("India's Population and Population Density Over Years", fontsize=14, fontweight='bold')
plt.xlabel("Year")
plt.ylabel("Population Density (people per sq km)", color='orange')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()


if 'Population' in data.columns:
    plt.figure(figsize=(10,6))
    plt.bar(data['Year'], data['Population'], color='lightblue')
    plt.title("India's Population Growth Over the Years", fontsize=14, fontweight='bold')
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()


plt.figure(figsize=(10,6))
plt.plot(data['Year'], data['Density'], marker='o', color='green')
plt.title("India's Population Density Over the Years", fontsize=14, fontweight='bold')
plt.xlabel("Year")
plt.ylabel("Population Density (people per sq km)")
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()