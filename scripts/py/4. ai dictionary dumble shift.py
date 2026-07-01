import matplotlib.pyplot as plt
import pandas as pd

# 1. Extraction of Data
raw_data = {
    'Word': ['Advancements', 'Surpasses', 'Intricate', 'Surpassing', 'Underscore', 
             'Underscores', 'Emphasizing', 'Showcasing', 'Realm', 'Delve', 
             'Underscoring', 'Aligns', 'Delves', 'Garnered', 'Comprehending', 
             'Showcases', 'Intricacies', 'Groundbreaking', 'Boasts'],
    'Pre_AI': [118, 122, 21, 58, 6, 3, 23, 20, 29, 13, 1, 60, 1, 21, 12, 9, 6, 7, 0],
    'Post_AI': [889, 409, 295, 277, 219, 210, 200, 185, 187, 146, 134, 184, 112, 113, 100, 73, 70, 49, 1]
}

df = pd.DataFrame(raw_data).sort_values(by='Post_AI', ascending=True)

# 2. Theme Configurations (720 DPI)
bg_color = '#121212'
text_color = '#E0E0E0'
pre_color = '#4ECDC4'   # Teal
post_color = '#FF6B6B'  # Coral
line_color = '#333333'

fig, ax = plt.subplots(figsize=(11, 8), dpi=720)
fig.patch.set_facecolor(bg_color)
ax.set_facecolor(bg_color)

# 3. Plotting the Shift Mechanics
ax.hlines(y=df['Word'], xmin=df['Pre_AI'], xmax=df['Post_AI'], 
          color=line_color, linewidth=2.5, zorder=1)
ax.scatter(df['Pre_AI'], df['Word'], color=pre_color, s=80, zorder=2, label='Pre-AI Baseline (2018-2021)')
ax.scatter(df['Post_AI'], df['Word'], color=post_color, s=80, zorder=2, label='Post-AI Era (2022-2026)')

# 4. Clean Design & Polish
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_color('#404040')
ax.xaxis.grid(True, linestyle='--', color='#404040', alpha=0.3, zorder=0)

# 5. Text & Metric Formatting
ax.tick_params(axis='y', colors=text_color, length=0, labelsize=10)
ax.tick_params(axis='x', colors=text_color, labelsize=10)
ax.set_xlabel('Absolute Frequency (Per 22,349 Abstracts)', color=text_color, fontsize=11, labelpad=12)

# Dynamic text labels for the frequency values next to the nodes
for idx, row in df.iterrows():
    # Only label Pre-AI if it doesn't crowd zero too heavily
    if row['Pre_AI'] > 10:
        ax.text(row['Pre_AI'] - 12, row['Word'], str(row['Pre_AI']), 
                color=pre_color, va='center', ha='right', fontsize=8, alpha=0.8)
    ax.text(row['Post_AI'] + 12, row['Word'], f"{row['Post_AI']} (+{row['Post_AI']-row['Pre_AI']})", 
            color=post_color, va='center', ha='left', fontsize=8, fontweight='bold')

# 6. Title and Legend Placement
plt.title('Frequency Spikes Across the Complete AI Dictionary', 
          color='white', fontsize=14, fontweight='bold', loc='left', pad=25)
ax.legend(loc='lower right', facecolor=bg_color, edgecolor='#404040', 
          labelcolor=text_color, framealpha=1, fontsize=9)

plt.xlim(-50, 1050)
plt.tight_layout()
plt.show()