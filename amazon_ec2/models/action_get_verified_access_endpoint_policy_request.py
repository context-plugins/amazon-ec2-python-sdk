from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetVerifiedAccessEndpointPolicyRequest(SdkBaseModel):
    action: Literal["GetVerifiedAccessEndpointPolicy"] = Field(
        default="GetVerifiedAccessEndpointPolicy", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_endpoint_id: str = Field(alias="VerifiedAccessEndpointId")
    """The ID of the Verified Access endpoint."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetVerifiedAccessEndpointPolicyRequestDict(TypedDict):
    action: Literal["GetVerifiedAccessEndpointPolicy"]
    version: Literal["2016-11-15"]
    verified_access_endpoint_id: str
    dry_run: NotRequired[bool]
