from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateVpcPeeringConnectionRequest(SdkBaseModel):
    peer_region: Optional[str] = Field(default=UNSET, alias="PeerRegion")
    """The Region code for the accepter VPC, if the accepter VPC is located in a Region other than the Region in which
    you make the request. Default: The Region in which you make the request."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the peering connection."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the requester VPC. You must specify this parameter in the request."""

    peer_vpc_id: Optional[str] = Field(default=UNSET, alias="PeerVpcId")
    """The ID of the VPC with which you are creating the VPC peering connection. You must specify this parameter in the
    request."""

    peer_owner_id: Optional[str] = Field(default=UNSET, alias="PeerOwnerId")
    """The Amazon Web Services account ID of the owner of the accepter VPC. Default: Your Amazon Web Services account
    ID"""


class CreateVpcPeeringConnectionRequestDict(TypedDict):
    peer_region: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    vpc_id: str
    peer_vpc_id: NotRequired[str]
    peer_owner_id: NotRequired[str]
