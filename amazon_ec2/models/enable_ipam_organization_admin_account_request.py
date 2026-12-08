from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableIpamOrganizationAdminAccountRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    delegated_admin_account_id: str = Field(alias="DelegatedAdminAccountId")
    """The Organizations member account ID that you want to enable as the IPAM account."""


class EnableIpamOrganizationAdminAccountRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    delegated_admin_account_id: str
