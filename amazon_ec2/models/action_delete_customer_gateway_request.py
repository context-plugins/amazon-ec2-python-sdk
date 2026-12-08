from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteCustomerGatewayRequest(SdkBaseModel):
    action: Literal["DeleteCustomerGateway"] = Field(default="DeleteCustomerGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    customer_gateway_id: str = Field(alias="CustomerGatewayId")
    """The ID of the customer gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteCustomerGatewayRequestDict(TypedDict):
    action: Literal["DeleteCustomerGateway"]
    version: Literal["2016-11-15"]
    customer_gateway_id: str
    dry_run: NotRequired[bool]
