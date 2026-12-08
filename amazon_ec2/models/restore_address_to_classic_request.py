from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestoreAddressToClassicRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    public_ip: str = Field(alias="PublicIp")
    """The Elastic IP address."""


class RestoreAddressToClassicRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    public_ip: str
