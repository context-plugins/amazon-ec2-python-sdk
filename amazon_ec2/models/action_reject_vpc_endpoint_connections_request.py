from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRejectVpcEndpointConnectionsRequest(SdkBaseModel):
    action: Literal["RejectVpcEndpointConnections"] = Field(default="RejectVpcEndpointConnections", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: str = Field(alias="ServiceId")
    """The ID of the service."""

    vpc_endpoint_ids: list[str] = Field(alias="VpcEndpointIds")
    """The IDs of the VPC endpoints."""


class ActionRejectVpcEndpointConnectionsRequestDict(TypedDict):
    action: Literal["RejectVpcEndpointConnections"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: str
    vpc_endpoint_ids: list[str]
