
---

# UTM Safety MBSE Framework

Repository for **Model-Based Systems Engineering (MBSE)** applied to **UTM (Unmanned Traffic Management) safety analysis**.

This repository supports the knowledge development and methodological foundation for constructing the two core components of the Doctoral's research:

the conceptual kernel of the proposal

the system architecture for UTM safety analysis

The project implements a lightweight Model-Based Systems Engineering (MBSE) environment for research, integrating requirements engineering, safety analysis, and knowledge representation.

The objective is to create a minimal yet functional academic framework capable of documenting, modeling, and analyzing safety structures in UTM (Unmanned Traffic Management) systems.

This framework provides a lightweight academic environment for:

* Fault Tree modeling
* Knowledge Graph generation
* Requirements management
* Visualization of safety dependencies

The repository integrates:

* StrictDoc for requirements engineering
* Cytoscape.js for graph visualization

The goal is to support **UTM safety research and thesis development**, inspired by methodologies used in aerospace systems engineering environments associated with organizations such as:

* NASA
* EUROCONTROL
* International Civil Aviation Organization

---

# Repository Structure

Project layout:

```
utm-safety-mbse-framework
│
├── requirements
│   └── utm_system.sdoc
│
├── fault_tree
│   └── utm_fault_tree.yaml
│
├── ontology
│   └── utm_ontology.ttl
│
├── knowledge_graph
│   └── graph.json
│
├── scripts
│   └── fault_tree_to_graph.py
│
├── web
│   ├── index.html
│   └── graph.js
│
├── requirements.txt
│
└── README.md
```

Description of components:

| Folder          | Description                                |
| --------------- | ------------------------------------------ |
| requirements    | System requirements managed with StrictDoc |
| fault_tree      | Fault Tree models written in YAML          |
| ontology        | RDF ontology definitions                   |
| knowledge_graph | Generated graph data                       |
| scripts         | Python scripts to convert models           |
| web             | Web interface for graph visualization      |

---

# Conceptual Architecture

The framework follows a simplified **MBSE pipeline**:

```
Requirements
      ↓
Fault Tree Model
      ↓
Python Transformation
      ↓
Knowledge Graph
      ↓
Interactive Visualization
```

This allows linking:

* system requirements
* failure events
* safety dependencies

---

# Installation

## 1 Install Python dependencies

Install required libraries:

```
pip install -r requirements.txt
```

Dependencies include:

* pyyaml
* rdflib
* strictdoc

---

# Running the System

## Step 1 — Define the Fault Tree

Edit the file:

```
fault_tree/utm_fault_tree.yaml
```

Example:

```yaml
top_event: Loss_of_Separation

nodes:

  Loss_of_Separation:
    type: OR
    children:
      - Conflict_Detection_Failure
      - Communication_Failure

  Conflict_Detection_Failure:
    type: OR
    children:
      - Trajectory_Prediction_Error
      - Surveillance_Latency

  Communication_Failure:
    type: OR
    children:
      - Data_Link_Loss
      - Network_Congestion
```

This file defines the **system safety model**.

---

## Step 2 — Generate the Knowledge Graph

Run the Python script:

```
python scripts/fault_tree_to_graph.py
```

Expected output:

```
Knowledge graph generated!
File: knowledge_graph/graph.json
```

The script converts the Fault Tree into a **graph representation**.

---

## Step 3 — Verify the Generated Graph

Open the file:

```
knowledge_graph/graph.json
```

Example structure:

```json
{
  "nodes": [
    {"data": {"id": "Loss_of_Separation"}},
    {"data": {"id": "Conflict_Detection_Failure"}},
    {"data": {"id": "Communication_Failure"}}
  ],
  "edges": [
    {"data": {"source": "Loss_of_Separation", "target": "Conflict_Detection_Failure"}},
    {"data": {"source": "Loss_of_Separation", "target": "Communication_Failure"}}
  ]
}
```

---

## Step 4 — Start Web Server

Run a local HTTP server from the repository root:

```
python -m http.server 8000
```

---

## Step 5 — Open Graph Visualization

Open in your browser:

```
http://localhost:8000/web/index.html
```

You should see an **interactive visualization of the Fault Tree graph**.

---

# Requirements Management

System requirements are managed using:

StrictDoc

Start the requirements server:

```
strictdoc server
```

Open the interface:

```
http://localhost:5111
```

You can:

* edit requirements
* add documentation
* track system constraints

Example requirement:

```
[REQUIREMENT]
UID: UTM-REQ-001
TITLE: Safe Separation
STATEMENT: The UTM system shall maintain safe separation between UAVs.
RATIONALE: Based on UTM safety requirements.
```

---

# Research Use Cases

This framework supports research tasks such as:

* UTM safety analysis
* Fault Tree modeling
* Knowledge Graph generation
* requirements traceability
* system safety documentation

Possible extensions include:

* probabilistic safety analysis
* Bayesian networks
* SPARQL querying
* integration with graph databases

---

# Development Workflow

Typical workflow:

```
1 edit fault tree model
2 run transformation script
3 regenerate knowledge graph
4 visualize graph
5 update requirements
```

---

# Future Improvements

Planned improvements may include:

* graphical Fault Tree editor
* RDF graph generation
* SPARQL queries
* graph database integration
* automatic diagram export
* requirements-to-failure traceability

---

# License

This repository is intended for **academic research and educational purposes**.

---

