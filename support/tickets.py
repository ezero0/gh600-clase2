"""Modelo mínimo de tickets, sin dependencias externas."""
from dataclasses import dataclass

@dataclass
class Ticket:
    title: str
    priority: str = 'normal'
    closed: bool = False

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError('El título es obligatorio')
        if self.priority not in {'normal', 'high'}:
            raise ValueError('Prioridad inválida')

    def close(self):
        self.closed = False  # Defecto intencional para el laboratorio 1