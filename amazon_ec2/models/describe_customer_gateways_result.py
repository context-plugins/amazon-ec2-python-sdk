from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_gateway import CustomerGateway, CustomerGatewayDict


class DescribeCustomerGatewaysResult(SdkBaseModel):
    customer_gateways: Optional[list[CustomerGateway]] = Field(default=UNSET, alias="CustomerGateways")
    """Information about one or more customer gateways."""


class DescribeCustomerGatewaysResultDict(TypedDict):
    customer_gateways: NotRequired[list[CustomerGatewayDict]]
