import typing as t


class Expense:
    def __init__(self, message_id: int, expense_message_id: int, 
                 total_amount: float, paid_by: int, description: t.Optional[str] = None,  
                 category: t.Optional[str] = None, expense_date: t.Optional[int] = None, 
                 is_recurring: t.Optional[bool] = None, frequency: t.Optional[str] = None, 
                 start_date: t.Optional[int] = None, end_date: t.Optional[int] = None):
        self.message_id = message_id
        self.expense_message_id = expense_message_id
        self.total_amount = total_amount
        self.description = description
        self.paid_by = paid_by
        self.category = category
        self.expense_date = expense_date
        self.is_recurring = is_recurring
        self.frequency = frequency
        self.start_date = start_date
        self.end_date = end_date
        
async def create_expense(db, expense: Expense) -> int:
    query = """
    INSERT INTO expenses(
        message_id, 
        expense_message_id,
        total_amount,
        paid_by,
        expense_date
    ) VALUES (?, ?, ?, ?, date('now'))
    """
    
    kwargs = (expense.message_id, expense.expense_message_id, expense.total_amount, expense.paid_by,)
    
    await db.execute(query, kwargs)

async def create_expense_split(db, expense_id: int, housemates_paid_dict: t.Dict[int, t.Any]):
    query = """
    INSERT INTO expense_splits(
        expense_id, 
        housemate_id,
        amount_owed,
        has_paid)
    VALUES
    (?)
    """
    
    for housemate_id in housemates_paid_dict:
        await db.execute(query, (expense_id, housemate_id, housemates_paid_dict["amount"], housemates_paid_dict["is_paid"]))
        