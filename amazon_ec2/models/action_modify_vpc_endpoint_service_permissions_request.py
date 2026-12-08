from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVpcEndpointServicePermissionsRequest(SdkBaseModel):
    action: Literal["ModifyVpcEndpointServicePermissions"] = Field(
        default="ModifyVpcEndpointServicePermissions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: str = Field(alias="ServiceId")
    """The ID of the service."""

    add_allowed_principals: Optional[list[str]] = Field(default=UNSET, alias="AddAllowedPrincipals")
    """The Amazon Resource Names (ARN) of the principals. Permissions are granted to the principals in this list. To
    grant permissions to all principals, specify an asterisk (*)."""

    remove_allowed_principals: Optional[list[str]] = Field(default=UNSET, alias="RemoveAllowedPrincipals")
    """The Amazon Resource Names (ARN) of the principals. Permissions are revoked for principals in this list."""


class ActionModifyVpcEndpointServicePermissionsRequestDict(TypedDict):
    action: Literal["ModifyVpcEndpointServicePermissions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: str
    add_allowed_principals: NotRequired[list[str]]
    remove_allowed_principals: NotRequired[list[str]]
