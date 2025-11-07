"""
Résumé du module.
Module principal pour le système de navigation pour malvoyants.
"""


# main.py

from navigation.graph import NavigationGraph


def main():
    """Boucle principale du système de navigation pour malvoyants."""
    print("=== Système de navigation pour malvoyants ===\n")

    nav_graph = NavigationGraph()

    # Exemple de configuration de graphe (bâtiment simplifié)
    nav_graph.add_edge("Entrée", "Hall")
    nav_graph.add_edge("Hall", "Couloir A")
    nav_graph.add_edge("Couloir A", "Salle 1")
    nav_graph.add_edge("Couloir A", "Salle 2")
    nav_graph.add_edge("Hall", "Ascenseur")
    nav_graph.add_edge("Ascenseur", "Étage 1")
    nav_graph.add_edge("Étage 1", "Sortie")

    print("📊 Graphe actuel :")
    nav_graph.show_graph()

    print("\n🧠 Recherche de chemin :")
    start = "Entrée"
    goal = "Sortie"
    path = nav_graph.find_path_bfs(start, goal)

    if path:
        print(f"✅ Chemin trouvé entre {start} et {goal} : {' -> '.join(path)}")
    else:
        print(f"❌ Aucun chemin trouvé entre {start} et {goal}")


if __name__ == "__main__":
    main()
