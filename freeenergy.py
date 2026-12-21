import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Function to load data from .xvg files
def load_xvg(file):
    # Load data from .xvg file, skipping comment lines starting with @ or #
    df = pd.read_csv(file, comment='@', delim_whitespace=True, header=None)
    
    # Print the first few rows of the dataframe for verification
    print(f"Data from {file}:")
    print(df.head())
    
    # Assuming the .xvg file has columns in the following order:
    # Delta_H, SD_H, T_Delta_S, SD_S, Delta_G, SD_G
    return {
        'Delta_H': df[0].mean(),
        'SD_H': df[1].mean(),
        'T_Delta_S': df[2].mean(),
        'SD_S': df[3].mean(),
        'Delta_G': df[4].mean(),
        'SD_G': df[5].mean(),
    }

# Load data from two .xvg files
data1 = load_xvg('cog_entropy_energy.xvg')  # Replace with your actual file path
data2 = load_xvg('DH_entropy_energy.xvg')  # Replace with your actual file path

# Prepare data for plotting
labels = ['ΔH', 'TΔS', 'ΔG']
values1 = [data1['Delta_H'], data1['T_Delta_S'], data1['Delta_G']]
sd_values1 = [data1['SD_H'], data1['SD_S'], data1['SD_G']]

values2 = [data2['Delta_H'], data2['T_Delta_S'], data2['Delta_G']]
sd_values2 = [data2['SD_H'], data2['SD_S'], data2['SD_G']]

# Define bar colors for ΔH, TΔS, and ΔG
colors = ['pink', 'green', 'skyblue']


# Create a figure with subplots
fig, axs = plt.subplots(2, 1, figsize=(6, 6), sharex=True)

# Plot bars for the first file with designated colors
bars1 = axs[0].bar(labels, values1, yerr=sd_values1, color=colors, alpha=0.7,
                   capsize=0, ecolor='black', error_kw={'elinewidth': 1, 'capsize':0})

# Customize the first subplot
axs[0].set_ylim(-15, 15)
axs[0].set_ylabel('Cognate', fontsize=14, fontweight='bold')
axs[0].grid(axis='y', alpha=0.7)

# Add y-values to bars for the top plot (File 1)
for i, bar in enumerate(bars1):
    yval = bar.get_height()
    sd_val = sd_values1[i]
    axs[0].text(bar.get_x() + bar.get_width() / 2, yval + sd_val + 0.5, f"{yval:.2f}", 
                ha='center', va='bottom', fontsize=8, fontweight='bold', color='black')

# Plot bars for the second file with designated colors
bars2 = axs[1].bar(labels, values2, yerr=sd_values2, color=colors, alpha=0.7,
                   capsize=0, ecolor='black', error_kw={'elinewidth': 1, 'capsize':0})

# Customize the second subplot
axs[1].set_ylim(-23, 15)
axs[1].set_ylabel('Energy (kcal/mol) DHBA', fontsize=14, fontweight='bold')
axs[1].grid(axis='y', alpha=0.7)

# Add y-values to bars for the bottom plot (File 2)
for i, bar in enumerate(bars2):
    yval = bar.get_height()
    sd_val = sd_values2[i]
    axs[1].text(bar.get_x() + bar.get_width() / 2, yval + sd_val + 0.5, f"{yval:.2f}", 
                ha='center', va='bottom', fontsize=8, fontweight='bold', color='black')

# Set x-axis label for the shared x-axis
axs[1].set_xlabel('Binding Free Energy', fontsize=12, fontweight='bold')
plt.xticks(rotation=0, fontweight='bold')  # Rotate x-axis labels for better readability

# Show the plot
plt.tight_layout()
plt.show()

