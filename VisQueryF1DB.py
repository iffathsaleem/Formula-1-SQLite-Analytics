import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from QueryF1DB import (
    circuits_per_country,
    races_per_season,
    constructors_per_nationality,
    points_and_races_per_constructor,
    fastest_lap_trend,
)



def circuits_per_country_visualization():
    df = circuits_per_country()
    plt.figure(figsize=(14, 8))
    sns.barplot(data=df, x='country', y='num_circuits')
    plt.title('Number of Circuits Available per Country')
    plt.xlabel('Country')
    plt.ylabel('Number of Circuits')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def races_per_season_visualization():
    df = races_per_season()
    plt.figure(figsize=(12, 8))
    sns.lineplot(data=df, x='year', y='num_races', marker='o')
    plt.title('Number of Races per Season')
    plt.xlabel('Year')
    plt.ylabel('Number of Races')
    plt.show()

def constructors_per_nationality_visualization():
    df = constructors_per_nationality()
    custom_palette = sns.color_palette("husl", n_colors=24)
    plt.figure(figsize=(15, 15))
    def autopct_format(pct):
        return f'{pct:.1f}%'
    wedges, texts, autotexts = plt.pie(df['num_constructors'], labels=df['nationality'], autopct=autopct_format, startangle=140, pctdistance=0.85, colors=custom_palette, textprops=dict(color="w"), wedgeprops=dict(edgecolor='black', linewidth=1.0))
    for text in autotexts:
        text.set_color('black')
    for text in autotexts:
        text.set_position((1.4 * text.get_position()[0], 1.4 * text.get_position()[1]))
    plt.title('Distribution of Constructors per Nationality')
    legend_labels = [f'{nat} ({count})' for nat, count in zip(df['nationality'], df['num_constructors'])]
    plt.legend(wedges, legend_labels, title="Nationality", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))
    plt.show()

def points_and_races_per_constructor_visualization():
    df = points_and_races_per_constructor()
    data_filtered = df[df['total_points'] > 100]
    plt.figure(figsize=(12, 8))
    colors = sns.color_palette(n_colors=2)
    n_groups = len(data_filtered)
    bar_height = 0.4
    indices_list = list(range(n_groups))
    plt.barh(indices_list, data_filtered['num_races'], color=colors[0], label='Number of Races', height=bar_height, align='center')
    plt.barh([y + bar_height for y in indices_list], data_filtered['total_points'], color=colors[1], label='Total Points', height=bar_height, align='center')
    plt.xlim(0, max(data_filtered['num_races'].max(), data_filtered['total_points'].max()) + 500)
    plt.xlabel('Counts', fontsize=14)
    plt.title('Total Races and Accumulated Points (with Points > 100) for Each F1 Constructor', fontsize=16)
    plt.ylabel('Constructor Name', fontsize=14)
    plt.yticks([y + bar_height / 2 for y in indices_list], data_filtered['name'], fontsize=12)
    plt.legend(title='Dataset', loc='upper right', fontsize=12)
    plt.tight_layout()
    plt.show()

def fastest_lap_trend_visualization():
    df = fastest_lap_trend()

    top_circuits = df['circuit'].value_counts().nlargest(5).index
    df = df[df['circuit'].isin(top_circuits)]

    fig, ax = plt.subplots(figsize=(12, 6))

    for i, circuit in enumerate(top_circuits):
        circuit_data = df[df['circuit'] == circuit]
        ax.plot(circuit_data['year'], circuit_data['fastest_lap_time'], label=circuit)

    ax.set_title('Fastest Lap Time Trend Over Years (Top 5 Circuits)')
    ax.set_xlabel('Year')
    ax.set_ylabel('Fastest Lap Time (seconds)')

    ax.legend(title='Circuit', loc='upper left', bbox_to_anchor=(1, 1), ncol=1)

    ax.grid(True)
    plt.tight_layout()
    plt.show()
