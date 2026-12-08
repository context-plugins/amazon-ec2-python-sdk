from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_instance_open_vpn_client_configuration_route import (
    VerifiedAccessInstanceOpenVpnClientConfigurationRoute,
    VerifiedAccessInstanceOpenVpnClientConfigurationRouteDict,
)


class VerifiedAccessInstanceOpenVpnClientConfiguration(SdkBaseModel):
    config: Optional[str] = Field(default=UNSET, alias="Config")
    """The base64-encoded Open VPN client configuration."""

    routes: Optional[list[VerifiedAccessInstanceOpenVpnClientConfigurationRoute]] = Field(default=UNSET, alias="Routes")
    """The routes."""


class VerifiedAccessInstanceOpenVpnClientConfigurationDict(TypedDict):
    config: NotRequired[str]
    routes: NotRequired[list[VerifiedAccessInstanceOpenVpnClientConfigurationRouteDict]]
