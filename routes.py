# routes.py
from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from extensions import db
from models import Transaction

main = Blueprint('main', __name__)

# 🏠 Home page — Add Transaction
@main.route('/')
def index():
    return render_template('index.html')


# 📦 Handle new transaction (POST)
@main.route('/transactions', methods=['POST'])
def add_transaction():
    try:
        data = request.form

        # Create new transaction entry
        t = Transaction(
            item_name=data.get('item_name'),
            carat=float(data.get('carat', 0)),
            gold_rate=float(data.get('gold_rate', 0)),
            gross_weight=float(data.get('gross_weight', 0)),
            net_weight=float(data.get('net_weight', 0)),
            gold_value=float(data.get('gold_value', 0)),
            total_value=float(data.get('total_value', 0)),
            net_payable=float(data.get('net_payable', 0)),
        )

        db.session.add(t)
        db.session.commit()

        return jsonify({"message": "✅ Transaction saved successfully!"}), 200

    except Exception as e:
        print("❌ Error while saving transaction:", e)
        return jsonify({"error": str(e)}), 400


# 📋 View all transactions
@main.route('/transactions', methods=['GET'])
def transactions():
    all_transactions = Transaction.query.order_by(Transaction.id.desc()).all()
    return render_template('transactions.html', transactions=all_transactions)


# ❌ Delete a transaction
@main.route('/delete/<int:id>')
def delete_transaction(id):
    t = Transaction.query.get_or_404(id)
    db.session.delete(t)
    db.session.commit()
    return redirect(url_for('main.transactions'))
