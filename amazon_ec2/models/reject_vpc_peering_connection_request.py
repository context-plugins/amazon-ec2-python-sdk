from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectVpcPeeringConnectionRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_peering_connection_id: str = Field(alias="VpcPeeringConnectionId")
    """The ID of the VPC peering connection."""


class RejectVpcPeeringConnectionRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    vpc_peering_connection_id: str
