# ev_charging_analysis.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from sklearn.cluster import KMeans

# ---------------------- Step 1: Load the Data ----------------------
# Load the EV charging log data
df = pd.read_csv("ev_charging_log.csv", parse_dates=["start_time", "end_time"])

# ---------------------- Step 2: Data Preprocessing ----------------------
# Calculate charging duration if not provided
if 'charging_duration' not in df.columns:
    df['charging_duration'] = (df['end_time'] - df['start_time']).dt.total_seconds() / 60  # in minutes

# Convert wait_time to minutes if it's a string
if 'wait_time' in df.columns and df['wait_time'].dtype == 'object':
    df['wait_time'] = pd.to_timedelta(df['wait_time']).dt.total_seconds() / 60  # in minutes

# Extract time features
df['hour'] = df['start_time'].dt.hour
df['weekday'] = df['start_time'].dt.day_name()

# ---------------------- Step 3: Usage Analysis ----------------------
# Total sessions per station
station_usage = df['station_id'].value_counts().reset_index()
station_usage.columns = ['station_id', 'session_count']

# Hourly usage pattern
hourly_usage = df.groupby('hour').size()

# Average wait time per station
avg_wait = df.groupby('station_id')['wait_time'].mean().reset_index()
avg_wait.columns = ['station_id', 'avg_wait_time_min']

# ---------------------- Step 4: Visualization ----------------------
# Plot station usage
plt.figure(figsize=(10, 5))
sns.barplot(x='station_id', y='session_count', data=station_usage.head(10), palette="Blues_d")
plt.title("Top 10 Most Used Charging Stations")
plt.xlabel("Station ID")
plt.ylabel("Number of Sessions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Plot hourly usage
plt.figure(figsize=(10, 5))
hourly_usage.plot(kind='bar', color='skyblue')
plt.title("Charging Sessions by Hour of Day")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Sessions")
plt.tight_layout()
plt.show()

# Plot average wait time
plt.figure(figsize=(10, 5))
sns.barplot(x='station_id', y='avg_wait_time_min', data=avg_wait.sort_values('avg_wait_time_min', ascending=False).head(10), palette="Reds")
plt.title("Top 10 Stations with Highest Average Wait Time")
plt.xlabel("Station ID")
plt.ylabel("Average Wait Time (min)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ---------------------- Step 5: Optimize Station Locations (Clustering) ----------------------
if 'latitude' in df.columns and 'longitude' in df.columns:
    coords = df[['latitude', 'longitude']]

    # Run K-Means to suggest 5 optimal locations
    kmeans = KMeans(n_clusters=5, random_state=42)
    kmeans.fit(coords)
    new_locations = kmeans.cluster_centers_

    print("\nSuggested New Station Locations (Latitude, Longitude):")
    for i, loc in enumerate(new_locations, 1):
        print(f"Location {i}: Latitude={loc[0]:.5f}, Longitude={loc[1]:.5f}")

# ---------------------- Step 6: Export Reports ----------------------
station_usage.to_csv("station_usage_summary.csv", index=False)
avg_wait.to_csv("station_wait_time_summary.csv", index=False)

print("\nAnalysis complete. Summary CSVs saved.")
