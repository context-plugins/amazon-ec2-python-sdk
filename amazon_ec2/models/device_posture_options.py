from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_trust_provider_request import ClientVpnTrustProviderRequest, ClientVpnTrustProviderRequestDict


class DevicePostureOptions(SdkBaseModel):
    trust_providers: Optional[list[ClientVpnTrustProviderRequest]] = Field(default=UNSET, alias="TrustProviders")
    """The device trust providers to configure for the Client VPN endpoint."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether device posture evaluation is enabled for the Client VPN endpoint. Specify false to disable
    device posture, which clears the configured device trust providers."""


class DevicePostureOptionsDict(TypedDict):
    trust_providers: NotRequired[list[ClientVpnTrustProviderRequestDict]]
    enabled: NotRequired[bool]
