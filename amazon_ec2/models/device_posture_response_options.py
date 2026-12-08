from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_trust_provider import ClientVpnTrustProvider, ClientVpnTrustProviderDict


class DevicePostureResponseOptions(SdkBaseModel):
    trust_providers: Optional[list[ClientVpnTrustProvider]] = Field(default=UNSET, alias="TrustProviders")
    """The device trust providers configured for the Client VPN endpoint."""


class DevicePostureResponseOptionsDict(TypedDict):
    trust_providers: NotRequired[list[ClientVpnTrustProviderDict]]
