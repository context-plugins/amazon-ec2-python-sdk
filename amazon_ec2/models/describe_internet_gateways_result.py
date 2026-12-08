from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internet_gateway import InternetGateway, InternetGatewayDict


class DescribeInternetGatewaysResult(SdkBaseModel):
    internet_gateways: Optional[list[InternetGateway]] = Field(default=UNSET, alias="InternetGateways")
    """Information about the internet gateways."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInternetGatewaysResultDict(TypedDict):
    internet_gateways: NotRequired[list[InternetGatewayDict]]
    next_token: NotRequired[str]
