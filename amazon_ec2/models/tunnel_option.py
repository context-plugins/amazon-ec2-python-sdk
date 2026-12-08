from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ike_versions_list_value import IkeVersionsListValue, IkeVersionsListValueDict
from .phase1_dh_group_numbers_list_value import Phase1DhGroupNumbersListValue, Phase1DhGroupNumbersListValueDict
from .phase1_encryption_algorithms_list_value import (
    Phase1EncryptionAlgorithmsListValue,
    Phase1EncryptionAlgorithmsListValueDict,
)
from .phase1_integrity_algorithms_list_value import (
    Phase1IntegrityAlgorithmsListValue,
    Phase1IntegrityAlgorithmsListValueDict,
)
from .phase2_dh_group_numbers_list_value import Phase2DhGroupNumbersListValue, Phase2DhGroupNumbersListValueDict
from .phase2_encryption_algorithms_list_value import (
    Phase2EncryptionAlgorithmsListValue,
    Phase2EncryptionAlgorithmsListValueDict,
)
from .phase2_integrity_algorithms_list_value import (
    Phase2IntegrityAlgorithmsListValue,
    Phase2IntegrityAlgorithmsListValueDict,
)
from .vpn_tunnel_log_options import VpnTunnelLogOptions, VpnTunnelLogOptionsDict


class TunnelOption(SdkBaseModel):
    outside_ip_address: Optional[str] = Field(default=UNSET, alias="OutsideIpAddress")
    """The external IP address of the VPN tunnel."""

    tunnel_inside_cidr: Optional[str] = Field(default=UNSET, alias="TunnelInsideCidr")
    """The range of inside IPv4 addresses for the tunnel."""

    tunnel_inside_ipv6_cidr: Optional[str] = Field(default=UNSET, alias="TunnelInsideIpv6Cidr")
    """The range of inside IPv6 addresses for the tunnel."""

    pre_shared_key: Optional[str] = Field(default=UNSET, alias="PreSharedKey")
    """The pre-shared key (PSK) to establish initial authentication between the virtual private gateway and the customer
    gateway."""

    phase1_lifetime_seconds: Optional[int] = Field(default=UNSET, alias="Phase1LifetimeSeconds")
    """The lifetime for phase 1 of the IKE negotiation, in seconds."""

    phase2_lifetime_seconds: Optional[int] = Field(default=UNSET, alias="Phase2LifetimeSeconds")
    """The lifetime for phase 2 of the IKE negotiation, in seconds."""

    rekey_margin_time_seconds: Optional[int] = Field(default=UNSET, alias="RekeyMarginTimeSeconds")
    """The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of
    the VPN connection performs an IKE rekey."""

    rekey_fuzz_percentage: Optional[int] = Field(default=UNSET, alias="RekeyFuzzPercentage")
    """The percentage of the rekey window determined by RekeyMarginTimeSeconds during which the rekey time is randomly
    selected."""

    replay_window_size: Optional[int] = Field(default=UNSET, alias="ReplayWindowSize")
    """The number of packets in an IKE replay window."""

    dpd_timeout_seconds: Optional[int] = Field(default=UNSET, alias="DpdTimeoutSeconds")
    """The number of seconds after which a DPD timeout occurs."""

    dpd_timeout_action: Optional[str] = Field(default=UNSET, alias="DpdTimeoutAction")
    """The action to take after a DPD timeout occurs."""

    phase1_encryption_algorithms: Optional[list[Phase1EncryptionAlgorithmsListValue]] = Field(
        default=UNSET, alias="Phase1EncryptionAlgorithms"
    )
    """The permitted encryption algorithms for the VPN tunnel for phase 1 IKE negotiations."""

    phase2_encryption_algorithms: Optional[list[Phase2EncryptionAlgorithmsListValue]] = Field(
        default=UNSET, alias="Phase2EncryptionAlgorithms"
    )
    """The permitted encryption algorithms for the VPN tunnel for phase 2 IKE negotiations."""

    phase1_integrity_algorithms: Optional[list[Phase1IntegrityAlgorithmsListValue]] = Field(
        default=UNSET, alias="Phase1IntegrityAlgorithms"
    )
    """The permitted integrity algorithms for the VPN tunnel for phase 1 IKE negotiations."""

    phase2_integrity_algorithms: Optional[list[Phase2IntegrityAlgorithmsListValue]] = Field(
        default=UNSET, alias="Phase2IntegrityAlgorithms"
    )
    """The permitted integrity algorithms for the VPN tunnel for phase 2 IKE negotiations."""

    phase1_dh_group_numbers: Optional[list[Phase1DhGroupNumbersListValue]] = Field(
        default=UNSET, alias="Phase1DHGroupNumbers"
    )
    """The permitted Diffie-Hellman group numbers for the VPN tunnel for phase 1 IKE negotiations."""

    phase2_dh_group_numbers: Optional[list[Phase2DhGroupNumbersListValue]] = Field(
        default=UNSET, alias="Phase2DHGroupNumbers"
    )
    """The permitted Diffie-Hellman group numbers for the VPN tunnel for phase 2 IKE negotiations."""

    ike_versions: Optional[list[IkeVersionsListValue]] = Field(default=UNSET, alias="IkeVersions")
    """The IKE versions that are permitted for the VPN tunnel."""

    startup_action: Optional[str] = Field(default=UNSET, alias="StartupAction")
    """The action to take when the establishing the VPN tunnels for a VPN connection."""

    log_options: Optional[VpnTunnelLogOptions] = Field(default=UNSET, alias="LogOptions")
    enable_tunnel_lifecycle_control: Optional[bool] = Field(default=UNSET, alias="EnableTunnelLifecycleControl")
    """Status of tunnel endpoint lifecycle control feature."""


class TunnelOptionDict(TypedDict):
    outside_ip_address: NotRequired[str]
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
    phase1_encryption_algorithms: NotRequired[list[Phase1EncryptionAlgorithmsListValueDict]]
    phase2_encryption_algorithms: NotRequired[list[Phase2EncryptionAlgorithmsListValueDict]]
    phase1_integrity_algorithms: NotRequired[list[Phase1IntegrityAlgorithmsListValueDict]]
    phase2_integrity_algorithms: NotRequired[list[Phase2IntegrityAlgorithmsListValueDict]]
    phase1_dh_group_numbers: NotRequired[list[Phase1DhGroupNumbersListValueDict]]
    phase2_dh_group_numbers: NotRequired[list[Phase2DhGroupNumbersListValueDict]]
    ike_versions: NotRequired[list[IkeVersionsListValueDict]]
    startup_action: NotRequired[str]
    log_options: NotRequired[VpnTunnelLogOptionsDict]
    enable_tunnel_lifecycle_control: NotRequired[bool]
