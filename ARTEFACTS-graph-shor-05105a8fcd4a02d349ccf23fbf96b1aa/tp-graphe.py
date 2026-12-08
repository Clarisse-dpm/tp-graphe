import numpy as np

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
    print(G)
    return G
parse_graph('ARTEFACTS-graph-shor-05105a8fcd4a02d349ccf23fbf96b1aa/data/graph-2.csv')