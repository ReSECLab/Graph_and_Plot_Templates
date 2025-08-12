import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.stats import linregress
import openpyxl

excel = pd.ExcelFile(r"C:\Users\lore9810\Documents\University\Data_Management\Github\Example-Graphs-Data.xlsx") #your path
df = pd.read_excel(excel) #turn excel sheet into a dataframe

print(df) #See dataframe
print(df.columns) #See column names

# Define variables: air temperature vs time
time = df["Date"]
air_temp = df["Mean Air Temperature (C) "]
wtr_temp = df["Mean Surface Temperature (C)"]

slope, intercept, r_value, p_value, std_err = linregress(air_temp, wtr_temp)
regression_line = slope * air_temp + intercept

#Make a line plot of Air temperature vs time
plt.scatter(air_temp, wtr_temp)
plt.plot(air_temp,regression_line, color='black', label=f'{slope:.3f}*x + {intercept:.3f}\n$R^2$ ={r_value**2:.3f}')
#Format plot

plt.title("Linear Regression Example", fontsize = 16)
plt.xticks(fontsize = 14)
plt.xlim(10,24)
plt.xlabel("Mean Air Temperature (°C)", fontsize = 14)

plt.ylim(10,24)
plt.ylabel("Mean Surface Temperature (°C)", fontsize = 14)
plt.yticks(fontsize = 14)
plt.legend()
plt.tight_layout()

plt.show()
plt.savefig("linear_regression_example.png")

