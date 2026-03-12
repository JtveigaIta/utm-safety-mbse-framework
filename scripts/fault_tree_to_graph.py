import yaml
import json
import os

# Descobre automaticamente a raiz do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT = os.path.join(BASE_DIR, "fault_tree", "utm_fault_tree.yaml")
OUTPUT = os.path.join(BASE_DIR, "knowledge_graph", "graph.json")

with open(INPUT, "r") as f:
    data = yaml.safe_load(f)

nodes = []
edges = []

for node, info in data["nodes"].items():

    nodes.append({"data": {"id": node}})

    for child in info.get("children", []):
        edges.append({
            "data": {
                "source": node,
                "target": child
            }
        })

graph = {
    "nodes": nodes,
    "edges": edges
}

os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)

with open(OUTPUT, "w") as f:
    json.dump(graph, f, indent=2)

print("Knowledge graph generated!")
print("File:", OUTPUT)