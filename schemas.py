from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: str
    email: str
    password: str
    role_id: Optional[int]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password: str
    role_id: Optional[int]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True

