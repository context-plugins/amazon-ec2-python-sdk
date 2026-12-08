from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_authority_configuration import ExternalAuthorityConfiguration, ExternalAuthorityConfigurationDict


class ActionModifyIpamScopeRequest(SdkBaseModel):
    action: Literal["ModifyIpamScope"] = Field(default="ModifyIpamScope", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_scope_id: str = Field(alias="IpamScopeId")
    """The ID of the scope you want to modify."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the scope you want to modify."""

    external_authority_configuration: Optional[ExternalAuthorityConfiguration] = Field(
        default=UNSET, alias="ExternalAuthorityConfiguration"
    )
    remove_external_authority_configuration: Optional[bool] = Field(
        default=UNSET, alias="RemoveExternalAuthorityConfiguration"
    )
    """Remove the external authority configuration. true to remove."""


class ActionModifyIpamScopeRequestDict(TypedDict):
    action: Literal["ModifyIpamScope"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_scope_id: str
    description: NotRequired[str]
    external_authority_configuration: NotRequired[ExternalAuthorityConfigurationDict]
    remove_external_authority_configuration: NotRequired[bool]
