from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionWithdrawByoipCidrRequest(SdkBaseModel):
    action: Literal["WithdrawByoipCidr"] = Field(default="WithdrawByoipCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr: str = Field(alias="Cidr")
    """The address range, in CIDR notation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionWithdrawByoipCidrRequestDict(TypedDict):
    action: Literal["WithdrawByoipCidr"]
    version: Literal["2016-11-15"]
    cidr: str
    dry_run: NotRequired[bool]
