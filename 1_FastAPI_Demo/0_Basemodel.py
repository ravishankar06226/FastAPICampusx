from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated

class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the user')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the user')]
 

d={'age':50,'weight':50}
a=UserInput(**d)

print(a)
print(type(a))
