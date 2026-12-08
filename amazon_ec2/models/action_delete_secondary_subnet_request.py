from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteSecondarySubnetRequest(SdkBaseModel):
    action: Literal["DeleteSecondarySubnet"] = Field(default="DeleteSecondarySubnet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    secondary_subnet_id: str = Field(alias="SecondarySubnetId")
    """The ID of the secondary subnet to delete."""


class ActionDeleteSecondarySubnetRequestDict(TypedDict):
    action: Literal["DeleteSecondarySubnet"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    secondary_subnet_id: str
