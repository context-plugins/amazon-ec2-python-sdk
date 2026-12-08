from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_fleet_error import DeleteFleetError, DeleteFleetErrorDict


class DeleteFleetErrorItem(SdkBaseModel):
    error: Optional[DeleteFleetError] = Field(default=UNSET, alias="Error")
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The ID of the EC2 Fleet."""


class DeleteFleetErrorItemDict(TypedDict):
    error: NotRequired[DeleteFleetErrorDict]
    fleet_id: NotRequired[str]
