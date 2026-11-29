import networkx as nx

NODOS_CAMPUS = [
    "Arena (Prestamos)", "Arena (Canchas de Futbol)", "Arena (Canchas de Tenis)",
    "Arena (Estacion)", "Ad Portas (Living)", "Ad Portas (Estudioteca)",
    "Atelier (Cafe Estudio)", "Atelier (Bienestar)", "FabLab", "Kioskos",
    "Punto Verde", "Meson", "Villa de Leyva", "CAF", "Puente Madera",
    "Puente Gris", "Puente Rojo", "INALDE", "Clinica", "Biblioteca",
    "Cancha Campus Principal", "Embarcadero",
    "Edificio A", "Edificio B", "Edificio C", "Edificio D", "Edificio E",
    "Edificio F", "Edificio G", "Edificio H", "Edificio K", "Edificio O",
]

CONEXIONES_CAMPUS = [
    ("Edificio A", "Puente Gris", 10), ("Edificio A", "Edificio B", 8),
    ("Edificio A", "Edificio C", 6), ("Edificio A", "Kioskos", 10),
    ("Edificio B", "Edificio C", 2), ("Edificio B", "Puente Gris", 15),
    ("Edificio B", "Kioskos", 15), ("Edificio B", "Punto Verde", 12),
    ("Edificio B", "Villa de Leyva", 16), ("Edificio C", "Kioskos", 11),
    ("Edificio D", "Villa de Leyva", 4), ("Edificio D", "Biblioteca", 9),
    ("Edificio D", "Edificio O", 5), ("Edificio D", "Edificio H", 16),
    ("Edificio D", "Cancha Campus Principal", 17), ("Edificio D", "Puente Rojo", 19),
    ("Edificio E", "Embarcadero", 3), ("Edificio E", "Puente Madera", 26),
    ("Edificio E", "Cancha Campus Principal", 10), ("Edificio E", "Edificio H", 23),
    ("Edificio E", "Edificio O", 22), ("Edificio E", "Biblioteca", 24),
    ("Edificio F", "Edificio H", 3), ("Edificio F", "Atelier (Cafe Estudio)", 5),
    ("Edificio F", "Atelier (Bienestar)", 8), ("Edificio F", "Puente Madera", 16),
    ("Edificio G", "Embarcadero", 5), ("Edificio G", "Ad Portas (Living)", 16),
    ("Edificio G", "Ad Portas (Estudioteca)", 28), ("Edificio G", "Puente Rojo", 19),
    ("Edificio G", "Edificio K", 39), ("Edificio H", "Atelier (Cafe Estudio)", 1),
    ("Edificio H", "Atelier (Bienestar)", 10), ("Edificio H", "CAF", 12),
    ("Edificio H", "Meson", 17), ("Edificio H", "Punto Verde", 9),
    ("Edificio H", "Biblioteca", 16), ("Edificio H", "Edificio O", 14),
    ("Edificio K", "Ad Portas (Estudioteca)", 11), ("Edificio K", "Puente Gris", 10),
    ("Edificio O", "Punto Verde", 3), ("Edificio O", "Biblioteca", 8),
    ("Edificio O", "Cancha Campus Principal", 15), ("Edificio O", "Puente Rojo", 19),
    ("Ad Portas (Estudioteca)", "Ad Portas (Living)", 11),
    ("Ad Portas (Estudioteca)", "Puente Rojo", 16),
    ("Ad Portas (Living)", "Puente Rojo", 7), ("Ad Portas (Living)", "Embarcadero", 17),
    ("Arena (Canchas de Futbol)", "Arena (Prestamos)", 9),
    ("Arena (Canchas de Futbol)", "FabLab", 18),
    ("Arena (Canchas de Futbol)", "Arena (Estacion)", 12),
    ("Arena (Canchas de Tenis)", "Arena (Prestamos)", 13),
    ("Arena (Canchas de Tenis)", "Clinica", 33),
    ("Arena (Estacion)", "Arena (Prestamos)", 9),
    ("Arena (Estacion)", "FabLab", 19), ("Arena (Prestamos)", "FabLab", 25),
    ("Atelier (Bienestar)", "Atelier (Cafe Estudio)", 6),
    ("Atelier (Bienestar)", "CAF", 4),
    ("Atelier (Bienestar)", "Cancha Campus Principal", 13),
    ("Atelier (Bienestar)", "Puente Madera", 16),
    ("Atelier (Bienestar)", "Meson", 11),
    ("Atelier (Cafe Estudio)", "Cancha Campus Principal", 8),
    ("Atelier (Cafe Estudio)", "Puente Madera", 12),
    ("Biblioteca", "Cancha Campus Principal", 17),
    ("Biblioteca", "Puente Rojo", 13), ("Biblioteca", "Villa de Leyva", 11),
    ("CAF", "Meson", 7), ("CAF", "Puente Madera", 14),
    ("Cancha Campus Principal", "Puente Madera", 17),
    ("Clinica", "INALDE", 20), ("Clinica", "Puente Madera", 38),
    ("Embarcadero", "Puente Rojo", 17), ("INALDE", "Puente Madera", 23),
    ("Punto Verde", "Puente Gris", 16), ("Puente Gris", "Villa de Leyva", 9),
    ("Puente Rojo", "Villa de Leyva", 7),
]


class GrafoCampus:
    def __init__(self):
        self.grafo = nx.Graph()
        self.grafo.add_nodes_from(NODOS_CAMPUS)
        self.grafo.add_weighted_edges_from(CONEXIONES_CAMPUS)

        # Precalculamos TODAS las distancias una sola vez al iniciar la API
        # Resultado: { "Edificio A": {"Edificio B": 8, "Edificio C": 6, ...}, ... }
        self.distancias: dict[str, dict[str, int]] = dict(
            nx.all_pairs_dijkstra_path_length(self.grafo, weight="weight")
        )

    def distancia_entre(self, origen: str, destino: str) -> int | None:
        """Consulta instantánea O(1) de distancia entre dos lugares."""
        return self.distancias.get(origen, {}).get(destino)

    def lugares_cercanos(self, origen: str, max_metros: int = 30) -> list[dict]:
        """Devuelve lugares dentro del radio ordenados de más cercano a más lejano."""
        dist_origen = self.distancias.get(origen)
        if not dist_origen:
            return []

        resultados = [
            {"lugar": nodo, "distancia_metros": dist}
            for nodo, dist in dist_origen.items()
            if nodo != origen and dist <= max_metros
        ]
        return sorted(resultados, key=lambda x: x["distancia_metros"])

    def ruta_mas_corta(self, inicio: str, fin: str) -> dict | None:
        """Calcula el camino paso a paso (solo cuando el usuario pide ver la ruta)."""
        try:
            distancia, camino = nx.single_source_dijkstra(
                self.grafo, source=inicio, target=fin, weight="weight"
            )
            return {"camino": camino, "distancia_metros": distancia}
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            return None


# Instancia única (Singleton) que importarán tus routers de FastAPI
campus_grafo = GrafoCampus()