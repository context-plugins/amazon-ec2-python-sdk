from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_trust_provider import DeviceTrustProviderOrStr
from .verified_access_instance_open_vpn_client_configuration import (
    VerifiedAccessInstanceOpenVpnClientConfiguration,
    VerifiedAccessInstanceOpenVpnClientConfigurationDict,
)
from .verified_access_instance_user_trust_provider_client_configuration import (
    VerifiedAccessInstanceUserTrustProviderClientConfiguration,
    VerifiedAccessInstanceUserTrustProviderClientConfigurationDict,
)


class ExportVerifiedAccessInstanceClientConfigurationResult(SdkBaseModel):
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version."""

    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Verified Access instance."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region."""

    device_trust_providers: Optional[list[DeviceTrustProviderOrStr]] = Field(
        default=UNSET, alias="DeviceTrustProviders"
    )
    """The device trust providers."""

    user_trust_provider: Optional[VerifiedAccessInstanceUserTrustProviderClientConfiguration] = Field(
        default=UNSET, alias="UserTrustProvider"
    )
    open_vpn_configurations: Optional[list[VerifiedAccessInstanceOpenVpnClientConfiguration]] = Field(
        default=UNSET, alias="OpenVpnConfigurations"
    )
    """The Open VPN configuration."""


class ExportVerifiedAccessInstanceClientConfigurationResultDict(TypedDict):
    version: NotRequired[str]
    verified_access_instance_id: NotRequired[str]
    region: NotRequired[str]
    device_trust_providers: NotRequired[list[DeviceTrustProviderOrStr]]
    user_trust_provider: NotRequired[VerifiedAccessInstanceUserTrustProviderClientConfigurationDict]
    open_vpn_configurations: NotRequired[list[VerifiedAccessInstanceOpenVpnClientConfigurationDict]]
