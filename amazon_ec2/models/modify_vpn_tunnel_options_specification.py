from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ike_versions_request_list_value import IkeVersionsRequestListValue, IkeVersionsRequestListValueDict
from .phase1_dh_group_numbers_request_list_value import (
    Phase1DhGroupNumbersRequestListValue,
    Phase1DhGroupNumbersRequestListValueDict,
)
from .phase1_encryption_algorithms_request_list_value import (
    Phase1EncryptionAlgorithmsRequestListValue,
    Phase1EncryptionAlgorithmsRequestListValueDict,
)
from .phase1_integrity_algorithms_request_list_value import (
    Phase1IntegrityAlgorithmsRequestListValue,
    Phase1IntegrityAlgorithmsRequestListValueDict,
)
from .phase2_dh_group_numbers_request_list_value import (
    Phase2DhGroupNumbersRequestListValue,
    Phase2DhGroupNumbersRequestListValueDict,
)
from .phase2_encryption_algorithms_request_list_value import (
    Phase2EncryptionAlgorithmsRequestListValue,
    Phase2EncryptionAlgorithmsRequestListValueDict,
)
from .phase2_integrity_algorithms_request_list_value import (
    Phase2IntegrityAlgorithmsRequestListValue,
    Phase2IntegrityAlgorithmsRequestListValueDict,
)
from .vpn_tunnel_log_options_specification import VpnTunnelLogOptionsSpecification, VpnTunnelLogOptionsSpecificationDict


class ModifyVpnTunnelOptionsSpecification(SdkBaseModel):
    tunnel_inside_cidr: Optional[str] = Field(default=UNSET, alias="TunnelInsideCidr")
    """The range of inside IPv4 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN
    connections that use the same virtual private gateway. Constraints: A size /30 CIDR block from the 169.254.0.0/16
    range. The following CIDR blocks are reserved and cannot be used: 169.254.0.0/30 169.254.1.0/30 169.254.2.0/30
    169.254.3.0/30 169.254.4.0/30 169.254.5.0/30 169.254.169.252/30"""

    tunnel_inside_ipv6_cidr: Optional[str] = Field(default=UNSET, alias="TunnelInsideIpv6Cidr")
    """The range of inside IPv6 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN
    connections that use the same transit gateway. Constraints: A size /126 CIDR block from the local fd00::/8 range."""

    pre_shared_key: Optional[str] = Field(default=UNSET, alias="PreSharedKey")
    """The pre-shared key (PSK) to establish initial authentication between the virtual private gateway and the customer
    gateway. Constraints: Allowed characters are alphanumeric characters, periods (.), and underscores (_). Must be
    between 8 and 64 characters in length and cannot start with zero (0)."""

    phase1_lifetime_seconds: Optional[int] = Field(default=UNSET, alias="Phase1LifetimeSeconds")
    """The lifetime for phase 1 of the IKE negotiation, in seconds. Constraints: A value between 900 and 28,800.
    Default: 28800"""

    phase2_lifetime_seconds: Optional[int] = Field(default=UNSET, alias="Phase2LifetimeSeconds")
    """The lifetime for phase 2 of the IKE negotiation, in seconds. Constraints: A value between 900 and 3,600. The
    value must be less than the value for Phase1LifetimeSeconds. Default: 3600"""

    rekey_margin_time_seconds: Optional[int] = Field(default=UNSET, alias="RekeyMarginTimeSeconds")
    """The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of
    the VPN connection performs an IKE rekey. The exact time of the rekey is randomly selected based on the value for
    RekeyFuzzPercentage. Constraints: A value between 60 and half of Phase2LifetimeSeconds. Default: 270"""

    rekey_fuzz_percentage: Optional[int] = Field(default=UNSET, alias="RekeyFuzzPercentage")
    """The percentage of the rekey window (determined by RekeyMarginTimeSeconds) during which the rekey time is randomly
    selected. Constraints: A value between 0 and 100. Default: 100"""

    replay_window_size: Optional[int] = Field(default=UNSET, alias="ReplayWindowSize")
    """The number of packets in an IKE replay window. Constraints: A value between 64 and 2048. Default: 1024"""

    dpd_timeout_seconds: Optional[int] = Field(default=UNSET, alias="DPDTimeoutSeconds")
    """The number of seconds after which a DPD timeout occurs. A DPD timeout of 40 seconds means that the VPN endpoint
    will consider the peer dead 30 seconds after the first failed keep-alive. Constraints: A value greater than or equal
    to 30. Default: 40"""

    dpd_timeout_action: Optional[str] = Field(default=UNSET, alias="DPDTimeoutAction")
    """The action to take after DPD timeout occurs. Specify restart to restart the IKE initiation. Specify clear to end
    the IKE session. Valid Values: clear | none | restart Default: clear"""

    phase1_encryption_algorithms: Optional[list[Phase1EncryptionAlgorithmsRequestListValue]] = Field(
        default=UNSET, alias="Phase1EncryptionAlgorithms"
    )
    """One or more encryption algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations. Valid
    values: AES128 | AES256 | AES128-GCM-16 | AES256-GCM-16"""

    phase2_encryption_algorithms: Optional[list[Phase2EncryptionAlgorithmsRequestListValue]] = Field(
        default=UNSET, alias="Phase2EncryptionAlgorithms"
    )
    """One or more encryption algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations. Valid
    values: AES128 | AES256 | AES128-GCM-16 | AES256-GCM-16"""

    phase1_integrity_algorithms: Optional[list[Phase1IntegrityAlgorithmsRequestListValue]] = Field(
        default=UNSET, alias="Phase1IntegrityAlgorithms"
    )
    """One or more integrity algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations. Valid
    values: SHA1 | SHA2-256 | SHA2-384 | SHA2-512"""

    phase2_integrity_algorithms: Optional[list[Phase2IntegrityAlgorithmsRequestListValue]] = Field(
        default=UNSET, alias="Phase2IntegrityAlgorithms"
    )
    """One or more integrity algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations. Valid
    values: SHA1 | SHA2-256 | SHA2-384 | SHA2-512"""

    phase1_dh_group_numbers: Optional[list[Phase1DhGroupNumbersRequestListValue]] = Field(
        default=UNSET, alias="Phase1DHGroupNumbers"
    )
    """One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 1 IKE negotiations.
    Valid values: 2 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24"""

    phase2_dh_group_numbers: Optional[list[Phase2DhGroupNumbersRequestListValue]] = Field(
        default=UNSET, alias="Phase2DHGroupNumbers"
    )
    """One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 2 IKE negotiations.
    Valid values: 2 | 5 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24"""

    ike_versions: Optional[list[IkeVersionsRequestListValue]] = Field(default=UNSET, alias="IKEVersions")
    """The IKE versions that are permitted for the VPN tunnel. Valid values: ikev1 | ikev2"""

    startup_action: Optional[str] = Field(default=UNSET, alias="StartupAction")
    """The action to take when the establishing the tunnel for the VPN connection. By default, your customer gateway
    device must initiate the IKE negotiation and bring up the tunnel. Specify start for Amazon Web Services to initiate
    the IKE negotiation. Valid Values: add | start Default: add"""

    log_options: Optional[VpnTunnelLogOptionsSpecification] = Field(default=UNSET, alias="LogOptions")
    enable_tunnel_lifecycle_control: Optional[bool] = Field(default=UNSET, alias="EnableTunnelLifecycleControl")
    """Turn on or off tunnel endpoint lifecycle control feature."""


class ModifyVpnTunnelOptionsSpecificationDict(TypedDict):
    tunnel_inside_cidr: NotRequired[str]
    tunnel_inside_ipv6_cidr: NotRequired[str]
    pre_shared_key: NotRequired[str]
    phase1_lifetime_seconds: NotRequired[int]
    phase2_lifetime_seconds: NotRequired[int]
    rekey_margin_time_seconds: NotRequired[int]
    rekey_fuzz_percentage: NotRequired[int]
    replay_window_size: NotRequired[int]
    dpd_timeout_seconds: NotRequired[int]
    dpd_timeout_action: NotRequired[str]
    phase1_encryption_algorithms: NotRequired[list[Phase1EncryptionAlgorithmsRequestListValueDict]]
    phase2_encryption_algorithms: NotRequired[list[Phase2EncryptionAlgorithmsRequestListValueDict]]
    phase1_integrity_algorithms: NotRequired[list[Phase1IntegrityAlgorithmsRequestListValueDict]]
    phase2_integrity_algorithms: NotRequired[list[Phase2IntegrityAlgorithmsRequestListValueDict]]
    phase1_dh_group_numbers: NotRequired[list[Phase1DhGroupNumbersRequestListValueDict]]
    phase2_dh_group_numbers: NotRequired[list[Phase2DhGroupNumbersRequestListValueDict]]
    ike_versions: NotRequired[list[IkeVersionsRequestListValueDict]]
    startup_action: NotRequired[str]
    log_options: NotRequired[VpnTunnelLogOptionsSpecificationDict]
    enable_tunnel_lifecycle_control: NotRequired[bool]
