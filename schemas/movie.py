from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Model(BaseModel):
    #nombre  tipo   si es opcional y valor por defecto
         
    id:     int
    cust_name: Optional[str] = None
    fecha_creacion:     datetime

    model_config  ={
        "json_schema_extra":{
            "examples":[
                {
                    "id":1,
                    "cust_name": "Ejemplo",
                    "fecha_creacion": "12-02-2023"
                }
            ]
        }
    }