import os
import urllib.request

# Create a data folder
os.makedirs('data', exist_ok=True)

# Download Jan-Jun 2024
for month in range(1, 7):
    month_str = f"{month:02d}"
    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-{month_str}.parquet"
    filename = f"data/yellow_tripdata_2024-{month_str}.parquet"
    
    if not os.path.exists(filename):
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(url, filename)
    else:
        print(f"Skipping {filename} (already exists)")

print("Download complete.")