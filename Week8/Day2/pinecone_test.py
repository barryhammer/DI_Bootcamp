from pinecone_datasets import load_dataset
import os
from pinecone import Pinecone
from pinecone import ServerlessSpec

if not os.environ.get("your-api-key"):
    from pinecone_notebooks.colab import Authenticate
    Authenticate()

# Initialize client
pc = Pinecone(api_key=os.environ.get("your-api-key""))

dataset = load_dataset('quora_all-MiniLM-L6-bm25')

# The metadata we need is actually stored in the "blob" column so let's rename it
dataset.documents.drop(['metadata'], axis=1, inplace=True)
dataset.documents.rename(columns={'blob': 'metadata'}, inplace=True)

# We don't need sparse_values for this demo either so let's drop those as well
dataset.documents.drop(['sparse_values'], axis=1, inplace=True)

# To speed things up in this demo, we will use 80K rows of the dataset between rows 240K -> 320K
dataset.documents.drop(dataset.documents.index[320_000:], inplace=True)
dataset.documents.drop(dataset.documents.index[:240_000], inplace=True)
dataset.head()

row1 = dataset.documents.iloc[0:1].to_dict(orient="records")[0]
dimension = len(row1['values'])
print(f"These embeddings have dimension {dimension}")

print("Here are some example questions in the data set:\n")
for r in dataset.documents.iloc[0:10].to_dict(orient="records"):
    print("  -" + r['metadata']['text'])

index_name = 'semantic-search-fast'

# Check if index already exists (it shouldn't if this is first time running the demo)
if not pc.has_index(name=index_name):
    # If does not exist, create index
    pc.create_index(
        name=index_name,
        dimension=384, # dimensionality of MiniLM
        metric='dotproduct',
        spec = ServerlessSpec(
            cloud='aws', 
            region='us-east-1'
        )
    )

# Initialize index client
index = pc.Index(name=index_name)

# View index stats
index.describe_index_stats()