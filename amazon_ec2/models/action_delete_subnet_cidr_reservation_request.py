from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteSubnetCidrReservationRequest(SdkBaseModel):
    action: Literal["DeleteSubnetCidrReservation"] = Field(default="DeleteSubnetCidrReservation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    subnet_cidr_reservation_id: str = Field(alias="SubnetCidrReservationId")
    """The ID of the subnet CIDR reservation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteSubnetCidrReservationRequestDict(TypedDict):
    action: Literal["DeleteSubnetCidrReservation"]
    version: Literal["2016-11-15"]
    subnet_cidr_reservation_id: str
    dry_run: NotRequired[bool]
