from qdrant_client import QdrantClient

# Initialize client
client = QdrantClient(url="http://localhost:6333")

# List all collections to verify storage is active
collections = client.get_collections()
print(collections)