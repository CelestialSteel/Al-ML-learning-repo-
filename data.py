import pandas as pd
import numpy as np
import requests

def download_dataset():
    # URL of the dataset
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"
    output_file = "vehicledata.csv"
    
    try:
        # Download the file
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError if the status is 4xx, 5xx
        
        # Save the file locally
        with open(output_file, 'wb') as f:
            f.write(response.content)
        print(f"Dataset successfully downloaded to {output_file}")
          # Load the data into a pandas DataFrame
        df = pd.read_csv(output_file, header=None)
        
        # Replace '?' with NaN
        df = df.replace('?', np.nan)
        
        # Add headers to the DataFrame
        headers = ["symboling","normalized-losses","make","fuel-type","aspiration", "num-of-doors","body-style",
                 "drive-wheels","engine-location","wheel-base", "length","width","height","curb-weight","engine-type",
                 "num-of-cylinders", "engine-size","fuel-system","bore","stroke","compression-ratio","horsepower",
                 "peak-rpm","city-mpg","highway-mpg","price"]
        df.columns = headers
        df=df.dropna(subset=["price"], axis=0)
        df.head(20)
        
        return df
    
    except Exception as e:
        print(f"Error downloading the dataset: {e}")
        return None

if __name__ == "__main__":
    # Download and load the dataset
    df = download_dataset()
    
    if df is not None:
        print("\nDataset Column Names:")
        for i, column in enumerate(df.columns):
            print(f"{i}. {column}")
        
        print("\nDataset Info:")
        print(df.info())
        
        print("\nFirst 5 rows of the dataset:")
        print(df.head())
