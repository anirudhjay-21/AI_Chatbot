from sqlalchemy.orm import Session
from app.db.models import TransactionDB

class TransactionProvider:

    """ Provides data to agents """

    def __init__(self, db: Session):
        self.db = db
    
    def get_by_transaction_id(self, transaction_id:str) -> TransactionDB | None:
        """Fetch transaction details using transaction id"""
        transaction = self.db.query(TransactionDB).filter(TransactionDB.transaction_id == transaction_id).first()
        return transaction
