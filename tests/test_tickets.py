import unittest
from support.tickets import Ticket

class TicketTests(unittest.TestCase):
    def test_title(self):
        with self.assertRaises(ValueError):
            Ticket(' ')
    def test_priority(self):
        with self.assertRaises(ValueError):
            Ticket('Error', 'unknown')
    def test_close(self):
        ticket = Ticket('Error de acceso')
        ticket.close()
        self.assertTrue(ticket.closed)