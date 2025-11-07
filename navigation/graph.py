"""Résumé de la classe NavigationGraph.

    Returns:
        None
    -----------
    Cette classe permet de créer un graphe de navigation pour la robotique,
    en ajoutant des noeuds et des arêtes,
    et en trouvant des chemins entre les noeuds."""

# navigation/graph.py

from collections import deque


class NavigationGraph:
    """Classe représentant un graphe de navigation pour la robotique."""
    def __init__(self):
        # Représentation du graphe sous forme de dictionnaire d’adjacence
        self.graph = {}

    def add_node(self, node: str):
        """Ajoute un noeud au graphe s'il n'existe pas déjà."""
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, node1: str, node2: str):
        """Crée une connexion bidirectionnelle entre deux noeuds."""
        self.add_node(node1)
        self.add_node(node2)
        if node2 not in self.graph[node1]:
            self.graph[node1].append(node2)
        if node1 not in self.graph[node2]:
            self.graph[node2].append(node1)

    def show_graph(self):
        """Affiche les connexions du graphe."""
        for node, neighbors in self.graph.items():
            print(f"{node} -> {', '.join(neighbors)}")

    def find_path_bfs(self, start: str, goal: str):
        """Trouve le chemin le plus court entre start et goal avec BFS."""
        if start not in self.graph or goal not in self.graph:
            print("Erreur : un des noeuds n'existe pas dans le graphe.")
            return None

        visited = set()
        queue = deque([(start, [start])])

        while queue:
            current, path = queue.popleft()
            if current == goal:
                return path
            visited.add(current)
            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
        return None


# Exemple d'utilisation
if __name__ == "__main__":
    nav_graph = NavigationGraph()
    nav_graph.add_edge("A", "B")
    nav_graph.add_edge("A", "C")
    nav_graph.add_edge("B", "D")
    nav_graph.add_edge("C", "D")
    nav_graph.add_edge("D", "E")

    print("Graphe de navigation:")
    nav_graph.show_graph()

    START_NODE = "A"
    GOAL_NODE = "E"
    PATH = nav_graph.find_path_bfs(START_NODE, GOAL_NODE)
    if PATH:
        print(f"Chemin le plus court de {START_NODE} à {GOAL_NODE}: "
              f"{' -> '.join(PATH)}")
    else:
        print(f"Aucun chemin trouvé de {START_NODE} à {GOAL_NODE}.")
