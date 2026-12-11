from pydantic import BaseModel 

class EmployeeCreate(BaseModel):
    FirstName: str
    Email : str
    Salary : float

class EmplyeeResponse(EmployeeCreate) :
    Employee_id: int
    #model_config = ConfigDict(from_atrributes = True)
    class Config:
        from_atrributes = True