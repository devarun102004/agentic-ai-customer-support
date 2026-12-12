
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from uuid import uuid4

from app.database.database import SessionLocal
from app.models.customer import Customer
from app.api.schemas.customer_schemas import CustomerCreate, CustomerResponse

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/customers", response_model=CustomerResponse, status_code=201)
def create_customer(
    request: CustomerCreate,
    db: Session = Depends(get_db)
):
    customer = Customer(
        customer_id=f"CUST-{uuid4().hex[:8].upper()}",
        name=request.name,
        email=request.email,
        phone=request.phone
    )

    db.add(customer)

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Customer with this email already exists"
        )

    return customer
