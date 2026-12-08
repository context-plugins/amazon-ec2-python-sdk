from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_peering_connection import VpcPeeringConnection, VpcPeeringConnectionDict


class DescribeVpcPeeringConnectionsResult(SdkBaseModel):
    vpc_peering_connections: Optional[list[VpcPeeringConnection]] = Field(default=UNSET, alias="VpcPeeringConnections")
    """Information about the VPC peering connections."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeVpcPeeringConnectionsResultDict(TypedDict):
    vpc_peering_connections: NotRequired[list[VpcPeeringConnectionDict]]
    next_token: NotRequired[str]
