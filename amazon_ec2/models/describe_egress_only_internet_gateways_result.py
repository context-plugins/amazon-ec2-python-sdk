from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .egress_only_internet_gateway import EgressOnlyInternetGateway, EgressOnlyInternetGatewayDict


class DescribeEgressOnlyInternetGatewaysResult(SdkBaseModel):
    egress_only_internet_gateways: Optional[list[EgressOnlyInternetGateway]] = Field(
        default=UNSET, alias="EgressOnlyInternetGateways"
    )
    """Information about the egress-only internet gateways."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeEgressOnlyInternetGatewaysResultDict(TypedDict):
    egress_only_internet_gateways: NotRequired[list[EgressOnlyInternetGatewayDict]]
    next_token: NotRequired[str]
