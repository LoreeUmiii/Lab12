from dataclasses import dataclass

@dataclass
class Rotta:
    id : int
    id_magazzino1 : int
    id_magazzino2 : int
    distanza : float
    tipo_strada : str
    durata : str
    anno : int

    def __str__(self) -> str:
        return f"Rotta {self.id} da {self.id_magazzino1} a {self.id_magazzino2} - Anno: {self.anno} "

    def __repr__(self) -> str:
        return f"Rotta {self.id} da {self.id_magazzino1} a {self.id_magazzino2} - Anno: {self.anno} "

    def __hash__(self) -> int:
        return hash(self.id)

