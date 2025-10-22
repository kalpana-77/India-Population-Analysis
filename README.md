 🇮🇳 India’s Historical Population and Density Analysis

 📘 Overview
This project visualizes **India’s population growth and population density trends** over the years using Python.  
By analyzing real-world data, it demonstrates how data visualization can provide meaningful insights into long-term demographic changes.

---

 🎯 Objective
To analyze and visualize the growth of India’s population and population density across decades using Python libraries such as **Pandas** and **Matplotlib**.

---
 🧠 Key Learning Outcomes
- Load and clean datasets using **Pandas**  
- Create clear and effective **bar and line charts** using **Matplotlib**  
- Understand the relationship between **population growth** and **population density**  
- Interpret demographic patterns through visual insights  

---

## 🧰 Tools and Technologies Used
- **Language:** Python  
- **Libraries:** Pandas, Matplotlib  
- **Dataset:** India Historical Population and Density Data (`.csv` file)

---

 📂 Project Structure
```

India_Population_Analysis/
│
├── data science task 1.py        # Main Python script for visualization
├── 1.1 - India_Historical_Population_Density_Data.csv  # Dataset (local file)
├── README.md                     # Project documentation
└── output_charts/                # Folder for saving generated graphs (optional)

````

---

 ⚙️ How It Works
1. Import necessary libraries: **Pandas** and **Matplotlib**  
2. Load the dataset and rename columns for readability  
3. Plot multiple charts:
   - Combined chart showing **Population vs Population Density**
   - Bar chart for **Population Growth**
   - Line chart for **Population Density Trend**
4. Customize charts with titles, labels, and gridlines for clarity.

---

 💻 Code Highlights
```python
import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\DELL\Downloads\1.1 - India_Historical_Population_Density_Data.csv"
data = pd.read_csv(file_path)

data.rename(columns={'year': 'Year', 'Population_Density': 'Density'}, inplace=True)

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
````

---

 📊 Output Visualizations

* 📈 **Combined chart:** Population and Population Density over years
* 📉 **Line chart:** India’s Population Density trend
* 📊 **Bar chart:** India’s Population Growth over time

*(Add screenshots of your generated charts here)*

---

🧩 Insights

* India’s population has consistently increased over the years.
* The population density has steadily risen, reflecting significant demographic expansion.
* Visualizations highlight the effect of population growth and urbanization.

---

🚀 How to Run the Project

1. Install dependencies:

   ```bash
   pip install pandas matplotlib
   ```
2. Place your CSV dataset in the same folder as the Python file.
3. Run the script:

   ```bash
   python "data science task 1.py"
   ```

---
 🌱 Future Enhancements

* Compare India’s data with other countries’ population trends.
* Integrate **Seaborn** or **Plotly** for interactive visualizations.
* Add automated data fetching from online sources (e.g., World Bank API).

---

🏷️ Tags

`#Python` `#Pandas` `#Matplotlib` `#DataScience` `#DataVisualization` `#PopulationAnalysis` `
