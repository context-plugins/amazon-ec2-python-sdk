from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachInternetGatewayRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    internet_gateway_id: str = Field(alias="InternetGatewayId")
    """The ID of the internet gateway."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""


class AttachInternetGatewayRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    internet_gateway_id: str
    vpc_id: str
