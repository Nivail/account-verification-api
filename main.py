from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Account Verification API", version="1.0.0")

class Account(BaseModel):
    id: int
    name: str
    email: str
    verified: bool

accounts = [
    Account(id=1, name="Abel Tadesse", email="abel@example.com", verified=True),
    Account(id=2, name="Liya Bekele", email="liya@example.com", verified=False),
]

@app.get("/api/accounts", response_model=List[Account])
def list_accounts():
    return accounts

@app.get("/api/accounts/{account_id}", response_model=Account)
def get_account(account_id: int):
    for account in accounts:
        if account.id == account_id:
            return account
    raise HTTPException(status_code=404, detail="Account not found")

class VerifyRequest(BaseModel):
    account_id: int

@app.post("/api/verify")
def verify_account(request: VerifyRequest):
    for account in accounts:
        if account.id == request.account_id:
            account.verified = True
            return {"message": f"Account {account.id} verified"}
    raise HTTPException(status_code=404, detail="Account not found")

