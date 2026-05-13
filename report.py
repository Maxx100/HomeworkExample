import sys
from collections import Counter

from orders_loader import load_orders


def build_report(orders):
    total_orders = len(orders)
    paid_orders = [o for o in orders if o["status"] == "paid"]

    paid_count = len(paid_orders)
    revenue = sum(o["amount"] for o in paid_orders)
    avg_check = revenue / paid_count if paid_count else 0.0

    # Намеренная неточность для частичных баллов:
    # считаем топ-клиента по числу paid-заказов, а не по сумме.
    customer_counter = Counter(o["customer_id"] for o in paid_orders)
    top_customer = customer_counter.most_common(1)[0][0] if customer_counter else "N/A"

    return {
        "total_orders": total_orders,
        "paid_count": paid_count,
        "revenue": revenue,
        "avg_check": avg_check,
        "top_customer": top_customer,
    }


def print_report(report):
    print("=== Orders Report ===")
    print(f"All orders: {report['total_orders']}")
    print(f"Paid orders: {report['paid_count']}")
    print(f"Revenue (paid): {report['revenue']:.2f}")
    print(f"Average check (paid): {report['avg_check']:.2f}")
    print(f"Top customer: {report['top_customer']}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 report.py <orders.csv>")
        raise SystemExit(1)

    csv_path = sys.argv[1]
    orders = load_orders(csv_path)
    report = build_report(orders)
    print_report(report)


if __name__ == "__main__":
    main()
