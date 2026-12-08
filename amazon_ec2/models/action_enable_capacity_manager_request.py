from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableCapacityManagerRequest(SdkBaseModel):
    action: Literal["EnableCapacityManager"] = Field(default="EnableCapacityManager", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    organizations_access: Optional[bool] = Field(default=UNSET, alias="OrganizationsAccess")
    """Specifies whether to enable cross-account access for Amazon Web Services Organizations. When enabled, Capacity
    Manager can aggregate data from all accounts in your organization. Default is false."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class ActionEnableCapacityManagerRequestDict(TypedDict):
    action: Literal["EnableCapacityManager"]
    version: Literal["2016-11-15"]
    organizations_access: NotRequired[bool]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
