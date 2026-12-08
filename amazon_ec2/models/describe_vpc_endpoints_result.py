from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict


class DescribeVpcEndpointsResult(SdkBaseModel):
    vpc_endpoints: Optional[list[VpcEndpoint]] = Field(default=UNSET, alias="VpcEndpoints")
    """Information about the VPC endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use when requesting the next set of items. If there are no additional items to return, the string is
    empty."""


class DescribeVpcEndpointsResultDict(TypedDict):
    vpc_endpoints: NotRequired[list[VpcEndpointDict]]
    next_token: NotRequired[str]
