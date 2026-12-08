from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisableIpamOrganizationAdminAccountRequest(SdkBaseModel):
    action: Literal["DisableIpamOrganizationAdminAccount"] = Field(
        default="DisableIpamOrganizationAdminAccount", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    delegated_admin_account_id: str = Field(alias="DelegatedAdminAccountId")
    """The Organizations member account ID that you want to disable as IPAM account."""


class ActionDisableIpamOrganizationAdminAccountRequestDict(TypedDict):
    action: Literal["DisableIpamOrganizationAdminAccount"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    delegated_admin_account_id: str
