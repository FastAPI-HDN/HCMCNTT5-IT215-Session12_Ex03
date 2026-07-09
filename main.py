from fastapi import FastAPI, status, Depends, HTTPException
from pydantic import BaseModel
from database import Engine, Base, get_db
from sqlalchemy.orm import Session
from models import ShipmentModel
import service as sv


# khởi tạo instance chạy FastAPI
app = FastAPI()


# khởi tạo các ORM model đã định nghĩa
Base.metadata.create_all(bind=Engine)


class ShipmentUpdate(BaseModel):
    receiver_name: str
    delivery_address: str


# ENDPOINT ROUTE
@app.patch("/shipments/{shipment_id}", tags=["QVLC"], status_code=status.HTTP_200_OK)
def update_shipment_route(shipment_id: int, update_req: ShipmentUpdate, db: Session = Depends(get_db)):

    result = sv.update_shipment_service(
        db=db, shipment_update=update_req, shipment_id=shipment_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy"
        )

    return {
        "message": "Câp nhật thành công",
        "data": result
    }