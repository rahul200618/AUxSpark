import sqlite3

TICKETS_A = [
    {"id": 1, "text": "refund please",      "category": "billing",   "order_id": "A1",  "priority": 3},
    {"id": 2, "text": "where is my order",  "category": "shipping",  "order_id": "A2",  "priority": 2},
    {"id": 3, "text": "double charge",      "category": "billing",   "order_id": None,  "priority": 5},
    {"id": 4, "text": "late delivery",      "category": "shipping",  "order_id": "A4",  "priority": 1},
    {"id": 5, "text": "app keeps crashing", "category": "technical", "order_id": None,  "priority": 4},
]

TICKETS_B = [
    {"id": 10, "text": "wrong item",     "category": "shipping", "order_id": "B1", "priority": 2},
    {"id": 11, "text": "card declined",  "category": "billing",  "order_id": "",   "priority": 4},
    {"id": 12, "text": "invoice wrong",  "category": "billing",  "order_id": "B3", "priority": 4},
    {"id": 13, "text": "package stuck",  "category": "shipping", "order_id": "B4", "priority": 5},
]


def _load_tickets(tickets):
    connection = sqlite3.connect(":memory:")
    connection.execute(
        """
        CREATE TABLE tickets (
            id,
            text,
            category TEXT,
            order_id TEXT,
            priority INTEGER
        )
        """
    )
    connection.executemany(
        """
        INSERT INTO tickets (id, text, category, order_id, priority)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            (
                ticket.get("id"),
                ticket.get("text"),
                ticket.get("category"),
                ticket.get("order_id"),
                ticket.get("priority"),
            )
            for ticket in tickets
        ],
    )
    return connection


def category_features(tickets):
    """Return sorted list of (category, ticket_count, round(avg_priority,2),
    high_priority_count) using a SQL GROUP BY over an in-memory sqlite table."""
    connection = _load_tickets(tickets)
    try:
        rows = connection.execute(
            """
            SELECT category, COUNT(*), AVG(priority),
                   SUM(CASE WHEN priority >= 4 THEN 1 ELSE 0 END)
            FROM tickets
            GROUP BY category
            ORDER BY category ASC
            """
        ).fetchall()
        return [
            (category, ticket_count, round(avg_priority, 2), high_priority_count)
            for category, ticket_count, avg_priority, high_priority_count in rows
        ]
    finally:
        connection.close()

def failing_billing_rows(tickets):
    """Data test: return the number of 'billing' tickets whose order_id is
    NULL or an empty string."""
    connection = _load_tickets(tickets)
    try:
        row = connection.execute(
            """
            SELECT COUNT(*)
            FROM tickets
            WHERE category = 'billing'
              AND (order_id IS NULL OR order_id = '')
            """
        ).fetchone()
        return row[0]
    finally:
        connection.close()
