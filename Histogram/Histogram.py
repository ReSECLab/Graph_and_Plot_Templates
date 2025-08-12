import matplotlib.pyplot as plt
import pandas as pd
import openpyxl

excel = pd.ExcelFile(r"C:\Users\lore9810\Documents\University\Data_Management\Github\Example-Graphs-Data.xlsx") #your path
df = pd.read_excel(excel) #turn excel sheet into a dataframe

print(df) #See dataframe
print(df.columns) #See column names

# Define variables: air temperature vs time
time = df["Date"]
air_temp = df["Mean Air Temperature (C) "]
wtr_temp = df["Mean Surface Temperature (C)"]


#Make a line plot of Air temperature vs time
plt.hist(wtr_temp, bins=15, color='skyblue', edgecolor='black')

plt.title("Water Temperature Frequency", fontsize=16)
plt.xlabel("Mean Surface Temperature (°C)", fontsize=14)
plt.ylabel("Frequency (Days)", fontsize=14)
plt.xticks(fontsize=12)
plt.yticks(fontsize=12)
plt.tight_layout()
plt.show()
plt.savefig("Histogram_example.png")