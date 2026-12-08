from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway import LocalGateway, LocalGatewayDict


class DescribeLocalGatewaysResult(SdkBaseModel):
    local_gateways: Optional[list[LocalGateway]] = Field(default=UNSET, alias="LocalGateways")
    """Information about the local gateways."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLocalGatewaysResultDict(TypedDict):
    local_gateways: NotRequired[list[LocalGatewayDict]]
    next_token: NotRequired[str]
