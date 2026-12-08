from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteIpamExternalResourceVerificationTokenRequest(SdkBaseModel):
    action: Literal["DeleteIpamExternalResourceVerificationToken"] = Field(
        default="DeleteIpamExternalResourceVerificationToken", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_external_resource_verification_token_id: str = Field(alias="IpamExternalResourceVerificationTokenId")
    """The token ID."""


class ActionDeleteIpamExternalResourceVerificationTokenRequestDict(TypedDict):
    action: Literal["DeleteIpamExternalResourceVerificationToken"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_external_resource_verification_token_id: str
