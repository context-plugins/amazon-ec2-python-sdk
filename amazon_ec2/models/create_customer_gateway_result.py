from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_gateway import CustomerGateway, CustomerGatewayDict


class CreateCustomerGatewayResult(SdkBaseModel):
    customer_gateway: Optional[CustomerGateway] = Field(default=UNSET, alias="CustomerGateway")


class CreateCustomerGatewayResultDict(TypedDict):
    customer_gateway: NotRequired[CustomerGatewayDict]
