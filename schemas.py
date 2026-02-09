from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    is_archived: Optional[Union[int, float]]=None


class ReadTrips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    is_archived: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None


class ReadActivities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    class Config:
        from_attributes = True


class TripCollaborators(BaseModel):
    user_id: int
    trip_id: int
    permission_level: Optional[str]=None


class ReadTripCollaborators(BaseModel):
    user_id: int
    trip_id: int
    permission_level: Optional[str]=None
    class Config:
        from_attributes = True




class PostActivities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None

    class Config:
        from_attributes = True



class PostTripCollaborators(BaseModel):
    user_id: Union[int, float] = Field(...)
    trip_id: Union[int, float] = Field(...)
    permission_level: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[Any]=None
    is_archived: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTripCollaboratorsUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    trip_id: Union[int, float] = Field(...)
    permission_level: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[Any]=None
    is_archived: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTripCollaboratorsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_trip_collaborators_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripCollaboratorsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_trip_collaborators_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
