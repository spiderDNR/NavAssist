# ai/engine_service.py
import threading
import time
from queue import Queue


class AIEngineService:
    """Service parallèle léger pour fusionner les données
    des capteurs et générer des alertes."""

    def __init__(self):
        # Queues pour chaque capteur
        self.lidar_data: Queue = Queue()
        self.imu_data: Queue = Queue()
        self.ultrasonic_data: Queue = Queue()

        # Données fusionnées
        self.fused_data = {}
        self.data_lock = threading.Lock()

        # Contrôle de la boucle principale
        self.running = False
        self.threads = []

    def start(self):
        """Démarre le service dans des threads séparés."""
        self.running = True
        t = threading.Thread(target=self._run)
        t.start()
        self.threads.append(t)

    def stop(self):
        """Arrête le service et attend la fin des threads."""
        self.running = False
        for t in self.threads:
            t.join()

    def _run(self):
        """Boucle principale pour traiter les données des capteurs."""
        while self.running:
            self._fuse_data()
            time.sleep(0.1)  # boucle légère toutes les 100 ms

    def _fuse_data(self):
        """Fusionne les données des capteurs et génère des alertes."""
        with self.data_lock:
            # Exemple : fusion simple (à compléter avec la logique réelle)
            self.fused_data = {
                "lidar": self._get_latest(self.lidar_data),
                "imu": self._get_latest(self.imu_data),
                "ultrasonic": self._get_latest(self.ultrasonic_data),
            }

            # Exemple d'alerte
            if self.fused_data.get("lidar") \
               and self.fused_data["lidar"].get("obstacle_distance", 10) < 0.5:
                self.fused_data["alert"] = "⚠️ Obstacle proche !"

    @staticmethod
    def _get_latest(queue: Queue):
        """Récupère le dernier élément de la queue si disponible."""
        if not queue.empty():
            item = None
            while not queue.empty():
                item = queue.get()
            return item
        return None
