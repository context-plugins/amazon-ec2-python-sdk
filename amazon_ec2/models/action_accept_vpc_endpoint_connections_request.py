from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAcceptVpcEndpointConnectionsRequest(SdkBaseModel):
    action: Literal["AcceptVpcEndpointConnections"] = Field(default="AcceptVpcEndpointConnections", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: str = Field(alias="ServiceId")
    """The ID of the VPC endpoint service."""

    vpc_endpoint_ids: list[str] = Field(alias="VpcEndpointIds")
    """The IDs of the interface VPC endpoints."""


class ActionAcceptVpcEndpointConnectionsRequestDict(TypedDict):
    action: Literal["AcceptVpcEndpointConnections"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: str
    vpc_endpoint_ids: list[str]
