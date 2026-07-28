from pydantic import Field,field_validator,BaseModel,ConfigDict
from typing import Optional
from bson.objectid import ObjectId


class Project(BaseModel):
    _id: Optional[ObjectId]
    project_id: str=Field(..., min_length=1)

    @field_validator('project_id')
    def validate_project_id(cls, value):
        if not value.isalnum():
            raise ValueError("Project id must be alphanumeric.")
        return value

    model_config = ConfigDict(
        arbitrary_types_allowed=True
    )
       
    