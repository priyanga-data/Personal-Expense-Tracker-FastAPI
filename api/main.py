from fastapi import FastAPI
from pydantic import BaseModel 

from database import engine, Base
import models

from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db
from models import ExpenseDB

from sqlalchemy import func


app = FastAPI()
Base.metadata.create_all(bind=engine)

class Expense(BaseModel):
    amount:float
    category:str
    date: str

expenses=[]

@app.get("/")
def home():
    return{"message":"Welcome to personal Expense Tracker API"}

@app.post("/expenses")
def add_expense(expense : Expense,db:Session=Depends(get_db)):
    new_expense =ExpenseDB(amount = expense.amount,category = expense.category, date = expense.date)
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return{
        "message":"Expense added sucessfully",
        "expense":new_expense
    }

@app.get("/expenses")
def get_expenses(db:Session=Depends(get_db)):
    return db.query(ExpenseDB).all()

@app.get("/expense/highest")
def get_highest_expense(db:Session=Depends(get_db)):
    highest = db.query(ExpenseDB).order_by(ExpenseDB.amount.desc()).first()
    if highest is None:
        return {"message": "No expenses found"}
    return highest

@app.get("/expenses/total")
def get_total_expenses(db:Session=Depends(get_db)):
    total = db.query(func.sum(ExpenseDB.amount)).scalar() or 0
    return{"total expenses" : total}

@app.get("/expenses/category/{category}")
def get_expenses_by_category(category:str,db:Session=Depends(get_db)):
    filtered_expenses=db.query(ExpenseDB).filter(ExpenseDB.category.ilike(category)).all()
    return filtered_expenses

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id:int,db:Session=Depends(get_db)):
   expense = db.query(ExpenseDB).filter(ExpenseDB.id==expense_id).first()
   if expense is None:
    return{"message":"no expenses available"}
   db.delete(expense)
   db.commit()
   return{
        "message":"expense deleted successfully",
        "deleted_expense": expense
    }

@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense,db:Session=Depends(get_db)):

    expense = db.query(ExpenseDB).filter(ExpenseDB.id == expense_id).first()
    if expense is None:
        return{"message":"no expenses available"}
    expense.amount = updated_expense.amount
    expense.category = updated_expense.category
    expense.date = updated_expense.date

    db.commit()
    db.refresh(expense)
    return {
        "message": "Expense updated successfully",
        "updated_expense":expense
    }