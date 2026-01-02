try:
    # Preferred when executed as a package
    from app.db.database import SessionLocal
    from app.db.models import Customer, TransactionDB
except ModuleNotFoundError:
    # Fallback when executed directly: add project root to sys.path
    import sys
    import os

    project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    from app.db.database import SessionLocal
    from app.db.models import Customer, TransactionDB


def seed_data():
    db = SessionLocal()

    try:
        # Create customers
        customer1 = Customer(id="CUST001", segment="Retail")
        customer2 = Customer(id="CUST002", segment="Premium")

        db.add_all([customer1, customer2])
        db.commit()

        # Create transactions
        transactions = [
            TransactionDB(
                transaction_id="TXN1001",
                customer_id="CUST001",
                amount=12000.0,
                currency="INR",
                merchant="Amazon",
                status="SETTLED",
                description="Order cancelled"
            ),
            TransactionDB(
                transaction_id="TXN1002",
                customer_id="CUST002",
                amount=450.0,
                currency="INR",
                merchant="Swiggy",
                status="FAILED",
                description="Payment failed"
            )
        ]

        db.add_all(transactions)
        db.commit()

    finally:
        db.close()
if __name__ == "__main__":
    seed_data()