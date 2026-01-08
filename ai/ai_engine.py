"""
AI Engine — Moteur d'intelligence pour le système de navigation.
================================================================

Ce module gère la logique d'intelligence artificielle du système :
- Il lance et coordonne plusieurs threads de capteurs
    (LiDAR, IMU, Ultrasons, etc.).
- Il fusionne les données reçues dans une structure partagée sécurisée.
- Il prend des décisions (direction, alerte, ralentissement, arrêt).
- Il communique avec le graphe de navigation et le visualiseur.

⚙️ Objectif :
Offrir un moteur modulaire et évolutif pouvant s'intégrer à différents capteurs
et à des modèles d'IA de plus en plus avancés
(réseau de neurones, apprentissage adaptatif...).
"""

import threading
import time
from queue import Queue
from typing import List


class AIEngine:
    """
    Classe principale du moteur IA.
    Elle orchestre les threads des capteurs
    et fusionne les données en temps réel.
    """

    def __init__(self):
        """
        Initialise le moteur IA avec :
        - des files de messages (Queue) pour chaque capteur,
        - un verrou (Lock) pour sécuriser les données partagées,
        - une variable interne pour stocker
        les dernières informations fusionnées.
        """
        self.lidar_data: Queue = Queue()
        self.imu_data: Queue = Queue()
        self.ultrasonic_data: Queue = Queue()

        # Données fusionnées entre capteurs
        self.fused_data = {}
        self.data_lock = threading.Lock()

        # Drapeau pour contrôler la boucle principale
        self.running = False
        # Liste des threads actifs — initialisée ici
        # pour être sûre qu'elle existe
        # même si start() n'a pas encore été appelée.
        self.threads: List[threading.Thread] = []

    # ==============================
    # SECTION CAPTEURS (THREADS)
    # ==============================

    def _lidar_thread(self):
        """
        Thread simulant la lecture de données LiDAR.
        --------------------------------------------------
        Dans une vraie implémentation :
        - ce thread lirait des distances et obstacles autour de l'utilisateur,
        - les données seraient poussées dans la queue lidar_data.
        """
        while self.running:
            simulated_lidar = {"obstacle_distance": 1.2}  # en mètres
            self.lidar_data.put(simulated_lidar)
            time.sleep(0.5)

    def _imu_thread(self):
        """
        Thread simulant la lecture de données IMU.
        --------------------------------------------------
        - Fournit orientation, accélération, inclinaison.
        - Utile pour savoir si l'utilisateur tourne, monte, ou tombe.
        """
        while self.running:
            simulated_imu = {"orientation": "stable", "acceleration": 0.1}
            self.imu_data.put(simulated_imu)
            time.sleep(0.3)

    def _ultrasonic_thread(self):
        """
        Thread simulant la lecture de capteurs ultrasoniques.
        --------------------------------------------------
        - Utile pour la détection d'obstacles à courte distance (< 1 m).
        """
        while self.running:
            simulated_ultrasonic = {"front_distance": 0.8}
            self.ultrasonic_data.put(simulated_ultrasonic)
            time.sleep(0.4)

    # ==============================
    # SECTION FUSION DES DONNÉES
    # ==============================

    def _fuse_sensor_data(self):
        """
        Fusionne les données provenant des différents capteurs
        en une structure cohérente et sécurisée par un Lock.

        Explication :
        -------------
        - Cette méthode est exécutée en boucle dans un thread séparé.
        - Elle combine les dernières valeurs disponibles dans les queues.
        - L'utilisation de `threading.Lock` garantit qu'aucun autre thread
          ne modifie les données pendant la fusion.
        """
        while self.running:
            with self.data_lock:
                fused = {}

                if not self.lidar_data.empty():
                    fused["lidar"] = self.lidar_data.get()

                if not self.imu_data.empty():
                    fused["imu"] = self.imu_data.get()

                if not self.ultrasonic_data.empty():
                    fused["ultrasonic"] = self.ultrasonic_data.get()

                # Exemple simple de fusion :
                # Si un obstacle est trop proche, on signale un danger.
                if (
                    "ultrasonic" in fused
                    and fused["ultrasonic"]["front_distance"] < 0.5
                ):
                    fused["alert"] = "⚠️ Obstacle proche à l'avant !"
                elif "lidar" in fused and fused["lidar"]["obstacle_distance"] < 1.0:
                    fused["alert"] = "⚠️Obstacles détectés à moyenne distance."
                else:
                    fused["alert"] = "✅ Zone dégagée."

                # Stockage sécurisé des données fusionnées
                self.fused_data = fused

            time.sleep(0.1)  # cycle de fusion rapide

    # ==============================
    # SECTION CONTRÔLE
    # ==============================

    def start(self):
        """
        Démarre tous les threads du moteur IA.
        --------------------------------------------------
        - Lancer les threads de capteurs.
        - Lancer le thread de fusion des données.
        """
        print("🧠 Démarrage du moteur IA...")
        self.running = True

        self.threads = [
            threading.Thread(target=self._lidar_thread, daemon=True),
            threading.Thread(target=self._imu_thread, daemon=True),
            threading.Thread(target=self._ultrasonic_thread, daemon=True),
            threading.Thread(target=self._fuse_sensor_data, daemon=True),
        ]

        for t in self.threads:
            t.start()

    def stop(self):
        """
        Arrête proprement tous les threads.
        --------------------------------------------------
        - Met fin à la boucle `while self.running`.
        - Attend la fin des threads.
        """
        print("🛑 Arrêt du moteur IA...")
        self.running = False
        for t in self.threads:
            t.join(timeout=1.0)

    def get_fused_data(self):
        """
        Retourne une copie sécurisée des dernières données fusionnées.
        --------------------------------------------------
        Permet à d'autres modules (comme le visualiseur
        ou le moteur de navigation)
        d'accéder à l'état des capteurs sans risque de corruption de données.
        """
        with self.data_lock:
            return self.fused_data.copy()
