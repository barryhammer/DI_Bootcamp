import pandas as pd

# Create a dictionary of films and actors
films = {
    "Some Like It Hot": "Tony Curtis",
    "Amadeus": "F. Murray Abraham",
    "Raiders Of The Lost Ark": "Harrison Ford"
}

# Convert the dictionary into a Pandas Series
series = pd.Series(films)

# Print the Pandas Series
print(series)