from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_vpn_tunnel_options_specification import (
    ModifyVpnTunnelOptionsSpecification,
    ModifyVpnTunnelOptionsSpecificationDict,
)


class ModifyVpnTunnelOptionsRequest(SdkBaseModel):
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the Amazon Web Services Site-to-Site VPN connection."""

    vpn_tunnel_outside_ip_address: str = Field(alias="VpnTunnelOutsideIpAddress")
    """The external IP address of the VPN tunnel."""

    tunnel_options: ModifyVpnTunnelOptionsSpecification = Field(alias="TunnelOptions")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    skip_tunnel_replacement: Optional[bool] = Field(default=UNSET, alias="SkipTunnelReplacement")
    """Choose whether or not to trigger immediate tunnel replacement. This is only applicable when turning on or off
    EnableTunnelLifecycleControl. Valid values: True | False"""

    pre_shared_key_storage: Optional[str] = Field(default=UNSET, alias="PreSharedKeyStorage")
    """Specifies the storage mode for the pre-shared key (PSK). Valid values are Standard (stored in Site-to-Site VPN
    service) or SecretsManager (stored in Amazon Web Services Secrets Manager)."""


class ModifyVpnTunnelOptionsRequestDict(TypedDict):
    vpn_connection_id: str
    vpn_tunnel_outside_ip_address: str
    tunnel_options: ModifyVpnTunnelOptionsSpecificationDict
    dry_run: NotRequired[bool]
    skip_tunnel_replacement: NotRequired[bool]
    pre_shared_key_storage: NotRequired[str]
