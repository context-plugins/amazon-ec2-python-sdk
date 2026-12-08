from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCapacityReservationBySplittingRequest(SdkBaseModel):
    action: Literal["CreateCapacityReservationBySplitting"] = Field(
        default="CreateCapacityReservationBySplitting", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    source_capacity_reservation_id: str = Field(alias="SourceCapacityReservationId")
    """The ID of the Capacity Reservation from which you want to split the capacity."""

    instance_count: int = Field(alias="InstanceCount")
    """The number of instances to split from the source Capacity Reservation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the new Capacity Reservation."""


class ActionCreateCapacityReservationBySplittingRequestDict(TypedDict):
    action: Literal["CreateCapacityReservationBySplitting"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    source_capacity_reservation_id: str
    instance_count: int
    tag_specifications: NotRequired[list[TagSpecificationDict]]
