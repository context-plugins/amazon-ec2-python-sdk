from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_ipam_scope_external_authority_configuration import TypeIpamScopeExternalAuthorityConfigurationOrStr


class IpamScopeExternalAuthorityConfiguration(SdkBaseModel):
    type_: Optional[TypeIpamScopeExternalAuthorityConfigurationOrStr] = Field(default=UNSET, alias="Type")
    """The type of external authority managing this scope. Currently supports Infoblox for integration with Infoblox
    Universal DDI."""

    external_resource_identifier: Optional[str] = Field(default=UNSET, alias="ExternalResourceIdentifier")
    """The identifier for the external resource managing this scope. For Infoblox integrations, this is the Infoblox
    resource identifier in the format .identity.account..."""


class IpamScopeExternalAuthorityConfigurationDict(TypedDict):
    type_: NotRequired[TypeIpamScopeExternalAuthorityConfigurationOrStr]
    external_resource_identifier: NotRequired[str]
