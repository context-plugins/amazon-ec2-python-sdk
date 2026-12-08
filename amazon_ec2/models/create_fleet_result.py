from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_fleet_error import CreateFleetError, CreateFleetErrorDict
from .create_fleet_instance import CreateFleetInstance, CreateFleetInstanceDict


class CreateFleetResult(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The ID of the EC2 Fleet."""

    errors: Optional[list[CreateFleetError]] = Field(default=UNSET, alias="Errors")
    """Information about the instances that could not be launched by the fleet. Supported only for fleets of type
    instant."""

    instances: Optional[list[CreateFleetInstance]] = Field(default=UNSET, alias="Instances")
    """Information about the instances that were launched by the fleet. Supported only for fleets of type instant."""


class CreateFleetResultDict(TypedDict):
    fleet_id: NotRequired[str]
    errors: NotRequired[list[CreateFleetErrorDict]]
    instances: NotRequired[list[CreateFleetInstanceDict]]
