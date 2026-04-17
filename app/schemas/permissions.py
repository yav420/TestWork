from pydantic import BaseModel, ConfigDict


class RoleBase(BaseModel):
    name: str


class RoleOut(RoleBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ResourceBase(BaseModel):
    name: str


class ResourceOut(ResourceBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class AccessRuleBase(BaseModel):
    role_id: int
    resource_id: int
    read: bool = False
    read_all: bool = False
    create: bool = False
    update: bool = False
    update_all: bool = False
    delete: bool = False
    delete_all: bool = False


class AccessRuleOut(AccessRuleBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class AccessRuleCreate(AccessRuleBase):
    pass