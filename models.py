# models.py
from extensions import db   # ✅ instead of from app import db
from datetime import datetime
import json


class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    item_name = db.Column(db.String(200))
    carat = db.Column(db.Float)
    gold_rate = db.Column(db.Float)
    gross_weight = db.Column(db.Float)
    net_weight = db.Column(db.Float)
    gold_value = db.Column(db.Float)
    labour_charge_percent = db.Column(db.Float)
    labour_per_gram = db.Column(db.Float)
    labour_value = db.Column(db.Float)
    discounted_labour_value = db.Column(db.Float)
    discount_on_labour = db.Column(db.Float)
    other_charges = db.Column(db.Float)
    select_option = db.Column(db.String(50))
    stones = db.Column(db.Text)  # store JSON array as text
    stone_value = db.Column(db.Float)
    total_value = db.Column(db.Float)
    exchange_gold = db.Column(db.String(10))
    old_gold_carat = db.Column(db.Float)
    old_gold_weight = db.Column(db.Float)
    old_gold_value = db.Column(db.Float)
    net_payable = db.Column(db.Float)

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'item_name': self.item_name,
            'carat': self.carat,
            'gold_rate': self.gold_rate,
            'gross_weight': self.gross_weight,
            'net_weight': self.net_weight,
            'gold_value': self.gold_value,
            'labour_charge_percent': self.labour_charge_percent,
            'labour_per_gram': self.labour_per_gram,
            'labour_value': self.labour_value,
            'discounted_labour_value': self.discounted_labour_value,
            'other_charges': self.other_charges,
            'select_option': self.select_option,
            'stones': json.loads(self.stones) if self.stones else [],
            'stone_value': self.stone_value,
            'total_value': self.total_value,
            'exchange_gold': self.exchange_gold,
            'old_gold_carat': self.old_gold_carat,
            'old_gold_weight': self.old_gold_weight,
            'old_gold_value': self.old_gold_value,
            'net_payable': self.net_payable,
        }

