from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .peering_connection_options_request import PeeringConnectionOptionsRequest, PeeringConnectionOptionsRequestDict


class ModifyVpcPeeringConnectionOptionsRequest(SdkBaseModel):
    accepter_peering_connection_options: Optional[PeeringConnectionOptionsRequest] = Field(
        default=UNSET, alias="AccepterPeeringConnectionOptions"
    )
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    requester_peering_connection_options: Optional[PeeringConnectionOptionsRequest] = Field(
        default=UNSET, alias="RequesterPeeringConnectionOptions"
    )
    vpc_peering_connection_id: str = Field(alias="VpcPeeringConnectionId")
    """The ID of the VPC peering connection."""


class ModifyVpcPeeringConnectionOptionsRequestDict(TypedDict):
    accepter_peering_connection_options: NotRequired[PeeringConnectionOptionsRequestDict]
    dry_run: NotRequired[bool]
    requester_peering_connection_options: NotRequired[PeeringConnectionOptionsRequestDict]
    vpc_peering_connection_id: str
