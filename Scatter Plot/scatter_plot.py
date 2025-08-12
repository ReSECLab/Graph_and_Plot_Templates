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


#Make a scatter plot of Air temperature vs time
plt.figure(figsize= (8,6))
plt.scatter(time, air_temp)


#Format plot


plt.title("Scatter Plot Example", fontsize = 16)
plt.xticks(rotation = 45, fontsize = 14)
plt.ylabel("Mean Air Temperature (°C)", fontsize = 14)
plt.yticks(fontsize = 14)
plt.tight_layout()
plt.show()
plt.savefig("Scatter_plot_example.png")