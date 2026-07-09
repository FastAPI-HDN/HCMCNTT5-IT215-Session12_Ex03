from sqlalchemy.orm import Session
from models import ShipmentModel


def update_shipment_service(db: Session, shipment_id: int, shipment_update):

    target_shipment_db = db.query(ShipmentModel).filter(
        ShipmentModel.id == shipment_id).first()

    if target_shipment_db is None:
        return None

    update_data = shipment_update.model_dump()

    for k, v in update_data.items():
        setattr(target_shipment_db, k, v)

    db.commit()
    db.refresh(target_shipment_db)

    return target_shipment_db