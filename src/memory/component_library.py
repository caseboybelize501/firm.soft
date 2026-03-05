import chromadb
from sentence_transformers import SentenceTransformer
import json

class ComponentLibrary:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection("components")
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')

    def add_component(self, component_data: dict):
        # Add component to library
        embedding = self.embedder.encode(component_data["name"])
        
        self.collection.add(
            documents=[component_data["datasheet_text"]],
            metadatas=[{
                "part_number": component_data["part_number"],
                "manufacturer": component_data["manufacturer"],
                "category": component_data["category"],
                "package": component_data["package"],
                "quantity_on_hand": component_data["quantity"]
            }],
            ids=[component_data["part_number"]],
            embeddings=[embedding]
        )

    def search(self, query: str, context: str = None) -> str:
        # Semantic search in component library
        embedding = self.embedder.encode(query)
        
        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=1
        )
        
        if results["documents"]:
            return results["documents"][0][0]
        return "No relevant information found"

    def get_component(self, part_number: str) -> dict:
        # Get component by part number
        try:
            result = self.collection.get(ids=[part_number])
            return result["metadatas"][0] if result["metadatas"] else {}
        except Exception as e:
            print(f"Component retrieval error: {e}")
            return {}

    def get_specs(self, component_name: str) -> dict:
        # Get component specifications
        return {
            "electrical": {},
            "timing": {},
            "pinout": []
        }