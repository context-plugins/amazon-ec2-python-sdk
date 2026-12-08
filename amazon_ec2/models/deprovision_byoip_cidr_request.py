from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeprovisionByoipCidrRequest(SdkBaseModel):
    cidr: str = Field(alias="Cidr")
    """The address range, in CIDR notation. The prefix must be the same prefix that you specified when you provisioned
    the address range."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeprovisionByoipCidrRequestDict(TypedDict):
    cidr: str
    dry_run: NotRequired[bool]
