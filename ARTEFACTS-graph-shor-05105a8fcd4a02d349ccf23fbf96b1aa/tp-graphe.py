#EXO1
import numpy as np
import math

def parse_graph(filename):
    G={}
    with open(filename, 'r') as fichier : 
        for line in fichier :
            line = line.strip()
            line = line.rstrip()
            line = line.split(',')
            if line[0] not in G.keys():
                G[line[0]]={}
            if line[1] not in G.keys():
                G[line[1]]={}
            G[line[0]][line[1]]= int(line[2])
    return G
parse_graph('ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-2.csv')


# ceci n'est pas forcément une bonne idée

G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f':{}
    # et on s'arrête là, car 'f' n'a pas d'arête de sortie
}

# et ceci doit être True aussi

import json

with open("ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-2.json") as f:
    g2ref = json.load(f) 
g2ref == parse_graph("ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-2.csv")


# et ceci doit être True aussi

with open("ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-3.json") as f:
    g3ref = json.load(f) 
g3ref == parse_graph("ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-3.csv")

# et ceci doit être True aussi

with open("ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-3.json") as f:
    g3ref = json.load(f) 
g3ref == parse_graph("ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-3.csv")


#EXO2


def number_vertices(graph):
    return len(graph.keys())

# pour vérifier: doit retourner True

print(number_vertices(G) == 6 and number_vertices(g2ref) == 6 and number_vertices(g3ref) == 7)

#EXO3

def reachables(graph, s):
    l=[s]
    visited = set(l)
    for i in graph[s].keys():
        visited = visited|reachables(graph, i)
    return visited


# pareil sur le graphe témoin du départ
# on énumère à la main les sommets à tester 
# et les résultats attendus

G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]

# on vérifie pour chacun qu'on
# obtient bien le résultat attendu
for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")
# pareil mais orienté test et pas debug
# on teste le résultat sur chaque sommet

"""for vertex, expected_reachables in reach_reachables.items():
    print(f"en partant de {vertex} → {expected_reachables == reachables(reach, vertex)}")"""



def shortest_distance(graph, v1, v2):
    # initialisation
    # on se définit une variable locale à la fonction
    # qui matérialise le marquage
    visited = {v1: 0}
    # ensuite on fait une boucle jusqu'à ce qu'une certaine condition soit remplie
    # souvenez-vous qu'on peut sortir d'un while avec 'break' - ou aussi 'return' d'ailleurs
    while True:
        # on va calculer les arêtes qui font partie de la bordure
        edges = set()
        # on énumère toutes les arêtes, et on ajoute dans
        # edges celles qui satisfont le critère
        for vertex in visited:
            for voisin in graph[vertex]:
                if voisin not in visited:
                    edges.add((vertex, voisin))
        # Si on n'a aucune arête, c'est que c'est raté
        if not edges:
            return None
        # Sinon on trouve la meilleure
        shortest_length = math.inf
        shortest_vertex = None
        for edge in edges:
            vertex, voisin = edge
            distance = visited[vertex] + graph[vertex][voisin]

            if distance < shortest_length:
                shortest_length = distance
                shortest_vertex = voisin

        # On marque le sommet trouvé
        visited[shortest_vertex] = shortest_length

        # Regardere si c'est le sommet
        if shortest_vertex == v2:
            return shortest_length

# doit renvoyer True
print(shortest_distance(G, 'a', 'f') == 23)
print(shortest_distance(G, 'a', 'e') == 20)
print(shortest_distance(G, 'c', 'b') is None)

G2 = parse_graph('ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-2.csv')
print(G2.keys())
shortest_distance(G2, 'v1', 'v6')
print(G2.keys())



def shortest_path(graph, v1, v2):
    visited = {v1: 0}
    previous = {v1: None}
    while True:
        edges = set()
        for vertex in visited:
            for voisin in graph[vertex]:
                if voisin not in visited:
                    edges.add((vertex, voisin))
        if not edges:
            return None
        shortest_length = math.inf
        shortest_vertex = None
        parent = None
        for edge in edges:
            vertex, voisin = edge
            distance = visited[vertex] + graph[vertex][voisin]
            if distance < shortest_length:
                shortest_length = distance
                shortest_vertex = voisin
                parent = vertex
        visited[shortest_vertex] = shortest_length
        previous[shortest_vertex] = parent
        if shortest_vertex == v2:
            path = []
            current = v2
            while current is not None:
                path.append(current)
                current = previous[current]
            return (shortest_length, path)
    
#pour vérifier
print(shortest_path(G, 'a', 'f')==(23,['f', 'c', 'a'] ))