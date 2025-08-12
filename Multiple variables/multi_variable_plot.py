import matplotlib.pyplot as plt
import pandas as pd
import openpyxl

excel = pd.ExcelFile(r"C:\Users\lore9810\Documents\University\Data_Management\Github\Example-Graphs-Data.xlsx") #your path
df = pd.read_excel(excel) #turn excel sheet into a dataframe

print(df) #See dataframe
print(df.columns) #See column names

# Define variables: air temperature, surface water temperature, time
time = df["Date"]
air_temp = df["Mean Air Temperature (C) "]
wtr_temp = df["Mean Surface Temperature (C)"]

#Make a line plot of Air temperature vs time
plt.figure(figsize= (8,6))
plt.plot(time, air_temp, color = "orange", label = "Air Temperature")
plt.plot(time, wtr_temp, color = "blue", label = "Surface Temperature")

#Format plot


plt.title("Line graph Example", fontsize = 16)
plt.xticks(rotation = 45, fontsize = 14)
plt.ylabel("Mean Temperature (°C)", fontsize = 14)
plt.yticks(fontsize = 14)
plt.legend()
plt.tight_layout()
plt.show()

plt.savefig("multi_variable_example.png")