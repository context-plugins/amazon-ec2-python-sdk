from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint_connection import VpcEndpointConnection, VpcEndpointConnectionDict


class DescribeVpcEndpointConnectionsResult(SdkBaseModel):
    vpc_endpoint_connections: Optional[list[VpcEndpointConnection]] = Field(
        default=UNSET, alias="VpcEndpointConnections"
    )
    """Information about the VPC endpoint connections."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVpcEndpointConnectionsResultDict(TypedDict):
    vpc_endpoint_connections: NotRequired[list[VpcEndpointConnectionDict]]
    next_token: NotRequired[str]
