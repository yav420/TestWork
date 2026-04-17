from sqlalchemy import Column, Integer, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database import Base

class AccessRule(Base):
    __tablename__ = "access_rules"

    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    resource_id = Column(Integer, ForeignKey("resources.id"), nullable=False)

    read = Column(Boolean, default=False)
    read_all = Column(Boolean, default=False)
    create = Column(Boolean, default=False)
    update = Column(Boolean, default=False)
    update_all = Column(Boolean, default=False)
    delete = Column(Boolean, default=False)
    delete_all = Column(Boolean, default=False)

    role = relationship("Role", back_populates="access_rules")
    resource = relationship("Resource", back_populates="access_rules")