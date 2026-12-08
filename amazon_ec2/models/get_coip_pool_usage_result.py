from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coip_address_usage import CoipAddressUsage, CoipAddressUsageDict


class GetCoipPoolUsageResult(SdkBaseModel):
    coip_pool_id: Optional[str] = Field(default=UNSET, alias="CoipPoolId")
    """The ID of the customer-owned address pool."""

    coip_address_usages: Optional[list[CoipAddressUsage]] = Field(default=UNSET, alias="CoipAddressUsages")
    """Information about the address usage."""

    local_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetCoipPoolUsageResultDict(TypedDict):
    coip_pool_id: NotRequired[str]
    coip_address_usages: NotRequired[list[CoipAddressUsageDict]]
    local_gateway_route_table_id: NotRequired[str]
    next_token: NotRequired[str]
