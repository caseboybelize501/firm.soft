import json
from src.memory.component_library import ComponentLibrary

class ComponentAgent:
    def __init__(self):
        self.library = ComponentLibrary()

    def process(self, action: str, component_data: dict = None) -> dict:
        if action == "add":
            return self._add_component(component_data)
        elif action == "search":
            return self._search_components(component_data)
        elif action == "generate_bom":
            return self._generate_bom(component_data)
        
        return {}

    def _add_component(self, data: dict) -> dict:
        # Add component to library
        self.library.add_component(data)
        return {"status": "added", "component_id": data["part_number"]}

    def _search_components(self, query: dict) -> dict:
        # Search components in library
        results = self.library.search(query["query"])
        return {"results": results}

    def _generate_bom(self, project_components: list) -> dict:
        # Generate BOM with sourcing links
        bom = []
        for comp in project_components:
            item = self.library.get_component(comp)
            bom.append({
                "part_number": item["part_number"],
                "quantity": 1,
                "digikey_link": item["datasheet_url"]
            })
        return {"bom": bom}