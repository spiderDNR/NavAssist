"""Visualisation interactive du graphe de navigation.
Utilise matplotlib et mplcursors pour afficher le graphe
et permettre l'interaction utilisateur."""

# navigation/visualizer.py

import matplotlib.pyplot as plt
import mplcursors
import networkx as nx


class GraphVisualizer:
    """Classe pour visualiser le graphe
    de navigation de manière interactive."""
    def __init__(self, nav_graph) -> None:
        """
        Initialise le visualiseur avec un objet NavigationGraph.
        """
        self.nav_graph = nav_graph
        self.graph: nx.Graph = nx.Graph()

        # Convertir le graphe interne (dict) en graphe NetworkX
        for node, neighbors in nav_graph.graph.items():
            for neighbor in neighbors:
                self.graph.add_edge(node, neighbor)

    def show(self):
        """
        Affiche le graphe de navigation de manière interactive.
        """
        plt.figure(figsize=(8, 6))
        plt.title("🧭 Visualisation interactive du graphe de navigation")

        # Placement des nœuds avec un layout agréable
        pos = nx.spring_layout(self.graph, seed=42, k=0.8)

        # Dessin du graphe
        nx.draw(
            self.graph,
            pos,
            with_labels=True,
            node_color="gold",
            node_size=1000,
            font_size=10,
            font_weight="bold",
            edge_color="gray",
        )

        # Curseur interactif pour le survol des nœuds
        cursor = mplcursors.cursor(hover=True)

        @cursor.connect("add")
        def on_hover(sel):
            # Correction ici : sel.index peut être un tuple
            index = sel.index[0] if isinstance(sel.index, tuple) else sel.index
            node_list = list(self.graph.nodes())
            if 0 <= index < len(node_list):
                node_name = node_list[index]
                sel.annotation.set_text(f"📍 {node_name}")
                sel.annotation.get_bbox_patch().set(fc="white", alpha=0.9)

        plt.tight_layout()
        plt.show()
