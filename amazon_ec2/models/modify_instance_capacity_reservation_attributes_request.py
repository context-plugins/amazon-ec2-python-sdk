from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict


class ModifyInstanceCapacityReservationAttributesRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance to be modified."""

    capacity_reservation_specification: CapacityReservationSpecification = Field(
        alias="CapacityReservationSpecification"
    )
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyInstanceCapacityReservationAttributesRequestDict(TypedDict):
    instance_id: str
    capacity_reservation_specification: CapacityReservationSpecificationDict
    dry_run: NotRequired[bool]
