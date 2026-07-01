import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# 1. Data Input
labels = ['Pre-AI Baseline\n(Jun 2018 - Nov 2021)', 'Post-AI Era\n(Dec 2022 - May 2026)']
values = [3532493, 3912663]

# 2. Styling Configurations (720 DPI Modern Dark Theme)
bg_color = '#121212'
text_color = '#E0E0E0'
colors = ['#4ECDC4', '#FF6B6B']  # Modern Teal & Coral

fig, ax = plt.subplots(figsize=(8, 6), dpi=720)
fig.patch.set_facecolor(bg_color)
ax.set_facecolor(bg_color)

# 3. Plotting
bars = ax.bar(labels, values, color=colors, width=0.4, zorder=3)

# 4. Clean Borders (Despining)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_color('#404040')

# 5. Formatting Axis & Grid
def millions(x, pos):
    return f'{x*1e-6:.1f}M'
ax.yaxis.set_major_formatter(FuncFormatter(millions))
ax.tick_params(axis='both', colors=text_color, labelsize=10, length=0)
ax.yaxis.grid(True, linestyle='--', color='#404040', alpha=0.3, zorder=0)

# 6. Data Labels
for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, yval + 60000, 
            f'{int(yval):,}', ha='center', va='bottom', color='white', fontweight='bold', fontsize=9)

# 7. Labels & Titles
plt.ylabel('Total Tokens (Millions)', color=text_color, fontsize=11, labelpad=15)
plt.title('Corpus Size Comparison: Total Tokens\n(Controlled at 22,349 Abstracts per Corpus)', 
          color='white', fontsize=13, fontweight='bold', pad=20)
plt.ylim(0, 4600000)

plt.tight_layout()
plt.show()