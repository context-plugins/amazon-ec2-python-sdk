from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVerifiedAccessGroupRequest(SdkBaseModel):
    action: Literal["ModifyVerifiedAccessGroup"] = Field(default="ModifyVerifiedAccessGroup", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_group_id: str = Field(alias="VerifiedAccessGroupId")
    """The ID of the Verified Access group."""

    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Verified Access instance."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access group."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyVerifiedAccessGroupRequestDict(TypedDict):
    action: Literal["ModifyVerifiedAccessGroup"]
    version: Literal["2016-11-15"]
    verified_access_group_id: str
    verified_access_instance_id: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
