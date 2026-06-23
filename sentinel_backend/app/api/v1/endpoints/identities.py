from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from neo4j import Session as GraphSession
from typing import Dict, Any

from app.api.dependencies import get_db, get_neo4j_session
from app.models.machine_identity import MachineIdentity
from app.services.attack_path_service import AttackPathService

router = APIRouter()

@router.get("/{identity_id}/attack-path", response_model=Dict[str, Any])
def get_identity_attack_path(
    identity_id: str,
    db: Session = Depends(get_db),
    graph: GraphSession = Depends(get_neo4j_session)
):
    identity = db.query(MachineIdentity).filter(MachineIdentity.id == identity_id).first()
    if not identity:
        raise HTTPException(status_code=404, detail="Identity not found")
        
    service = AttackPathService(graph)
    graph_data = service.get_attack_path(identity.arn)
    
    return graph_data
