from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCancelSpotInstanceRequestsRequest(SdkBaseModel):
    action: Literal["CancelSpotInstanceRequests"] = Field(default="CancelSpotInstanceRequests", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    spot_instance_request_ids: list[str] = Field(alias="SpotInstanceRequestIds")
    """The IDs of the Spot Instance requests."""


class ActionCancelSpotInstanceRequestsRequestDict(TypedDict):
    action: Literal["CancelSpotInstanceRequests"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    spot_instance_request_ids: list[str]
