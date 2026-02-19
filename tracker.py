#Function to initialize the budget with validation
def initialize_budget(amount: float, period: str = "weekly") -> dict:
    if not isinstance(amount, (int, float)):
        raise TypeError("Budget amount must be a number.")
    if amount < 0:
        raise ValueError("Budget amount must be non-negative.")

    return {
        "budget": round(float(amount), 2),
        "period": period,
        "spent": 0.0,
        "remaining": round(float(amount), 2),
    }
#handle five distinct transaction types: "income", "expense", "investment", "savings", and "debt"
def add_transaction(budget: dict, amount: float, transaction_type: str) -> dict:
    if not isinstance(amount, (int, float)):
        raise TypeError("Transaction amount must be a number.")
    if amount < 0:
        raise ValueError("Transaction amount must be non-negative.")
    if transaction_type not in ["income", "expense", "investment", "savings", "debt"]:
        raise ValueError("Invalid transaction type.")

    budget["spent"] += amount
    budget["remaining"] = round(budget["budget"] - budget["spent"], 2)
    return budget

#function for real time physical insight
