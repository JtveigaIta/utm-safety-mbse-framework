var cy = cytoscape({
container: document.getElementById('cy'),

elements: [
{ data: { id: 'Loss_of_Separation' } },
{ data: { id: 'Conflict_Detection_Failure' } },
{ data: { source: 'Loss_of_Separation', target: 'Conflict_Detection_Failure' } }
],

layout: { name: 'breadthfirst' },

style: [
{ selector: 'node', style: { 'label': 'data(id)' } },
{ selector: 'edge', style: { 'target-arrow-shape': 'triangle' } }
]
});