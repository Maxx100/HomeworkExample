import csv


def load_orders(path):
    """Читает CSV и возвращает список словарей заказов."""
    orders = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Намеренно упрощенно: без полноценной валидации полей.
            row["amount"] = float(row["amount"])
            orders.append(row)
    return orders
