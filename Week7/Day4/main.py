# uv is an ultra-fast Python package and project manager. It combines several separate Python tools 
#    into one command-line utility and typically runs 10–100x faster than pip.
# uv sync installs locked dependencies from uv.lock so setups stay consistent across machines.
# uv python install 3.12 downloads and manages Python runtimes.
# uvx ruff check runs a tool in a temporary, cached environment.
# https://www.youtube.com/watch?v=EXIgjIBu4EU - Pandas in 30 minutes

"""
Pandas - Data manipulation or analysis
Series - 1D labeled array (like a column)
DataFrame - 2D labeled data structure (like spreadsheet or SQL table or CSV file)

df = pd.read_csv('data.csv')
df = pd.read_excel('data.xlsx')
df = pd.DataFRame(data_dict) - load from dictionary

"""

# uv init . - Creates project files
# uv add pandas
# uv run
# uv run .\main.py

import pandas as pd

df = pd.read_csv(r"C:\Users\HP\OneDrive\Documents\GitHub\DI_Bootcamp\Week7\Day4\orders.csv")
print(df)

# df.info
# df.describe
# df.index
# df.columns.


"""
df["Country"] # Returns series, displays index of column Country.
df["Country", "Product"]
df.iloc[0] - All values for row index 0
list(df.iloc[10])
df.iloc[10][2]
df.iloc[10]["Country"] - Value of index 10, column Country.

df(df["Category"] == "Electronics") - Filters for all values where "Electronics" in column "Category".

Use ~ operator to show NOT filter.

df.loc[df["CustomerName"] == "Anna Ivanova] - Search by data instead of by index.
df.loc[df["Country"] == "USA", "Country"] = "United States" - Changes all data for df["Country"] == "USA" to
  new value "United States"
"""