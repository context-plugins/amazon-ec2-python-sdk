from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_connection_tracking_configuration import (
    DefaultConnectionTrackingConfiguration,
    DefaultConnectionTrackingConfigurationDict,
)
from .efa_info import EfaInfo, EfaInfoDict
from .enums.bandwidth_weighting_amazon_elastic_compute_cloud_operations_api import (
    BandwidthWeightingAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.ena_support import EnaSupportOrStr
from .enums.flexible_ena_queues_support import FlexibleEnaQueuesSupportOrStr
from .network_card_info import NetworkCardInfo, NetworkCardInfoDict


class NetworkInfo(SdkBaseModel):
    network_performance: Optional[str] = Field(default=UNSET, alias="NetworkPerformance")
    """The network performance."""

    maximum_network_interfaces: Optional[int] = Field(default=UNSET, alias="MaximumNetworkInterfaces")
    """The maximum number of network interfaces for the instance type."""

    maximum_network_cards: Optional[int] = Field(default=UNSET, alias="MaximumNetworkCards")
    """The maximum number of physical network cards that can be allocated to the instance."""

    default_network_card_index: Optional[int] = Field(default=UNSET, alias="DefaultNetworkCardIndex")
    """The index of the default network card, starting at 0."""

    network_cards: Optional[list[NetworkCardInfo]] = Field(default=UNSET, alias="NetworkCards")
    """Describes the network cards for the instance type."""

    ipv4_addresses_per_interface: Optional[int] = Field(default=UNSET, alias="Ipv4AddressesPerInterface")
    """The maximum number of IPv4 addresses per network interface."""

    ipv6_addresses_per_interface: Optional[int] = Field(default=UNSET, alias="Ipv6AddressesPerInterface")
    """The maximum number of IPv6 addresses per network interface."""

    ipv6_supported: Optional[bool] = Field(default=UNSET, alias="Ipv6Supported")
    """Indicates whether IPv6 is supported."""

    ena_support: Optional[EnaSupportOrStr] = Field(default=UNSET, alias="EnaSupport")
    """Indicates whether Elastic Network Adapter (ENA) is supported."""

    efa_supported: Optional[bool] = Field(default=UNSET, alias="EfaSupported")
    """Indicates whether Elastic Fabric Adapter (EFA) is supported."""

    efa_info: Optional[EfaInfo] = Field(default=UNSET, alias="EfaInfo")
    encryption_in_transit_supported: Optional[bool] = Field(default=UNSET, alias="EncryptionInTransitSupported")
    """Indicates whether the instance type automatically encrypts in-transit traffic between instances."""

    ena_srd_supported: Optional[bool] = Field(default=UNSET, alias="EnaSrdSupported")
    """Indicates whether the instance type supports ENA Express. ENA Express uses Amazon Web Services Scalable Reliable
    Datagram (SRD) technology to increase the maximum bandwidth used per stream and minimize tail latency of network
    traffic between EC2 instances."""

    bandwidth_weightings: Optional[list[BandwidthWeightingAmazonElasticComputeCloudOperationsApiOrStr]] = Field(
        default=UNSET, alias="BandwidthWeightings"
    )
    """A list of valid settings for configurable bandwidth weighting for the instance type, if supported."""

    flexible_ena_queues_support: Optional[FlexibleEnaQueuesSupportOrStr] = Field(
        default=UNSET, alias="FlexibleEnaQueuesSupport"
    )
    """Indicates whether changing the number of ENA queues is supported."""

    connection_tracking_configuration: Optional[DefaultConnectionTrackingConfiguration] = Field(
        default=UNSET, alias="ConnectionTrackingConfiguration"
    )
    secondary_network_supported: Optional[bool] = Field(default=UNSET, alias="SecondaryNetworkSupported")
    """Indicates whether secondary interface attachments from secondary network are supported."""

    maximum_secondary_network_interfaces: Optional[int] = Field(
        default=UNSET, alias="MaximumSecondaryNetworkInterfaces"
    )
    """The maximum number of secondary interfaces for the instance type."""

    ipv4_addresses_per_secondary_interface: Optional[int] = Field(
        default=UNSET, alias="Ipv4AddressesPerSecondaryInterface"
    )
    """The maximum number of IPv4 addresses per secondary interface."""


class NetworkInfoDict(TypedDict):
    network_performance: NotRequired[str]
    maximum_network_interfaces: NotRequired[int]
    maximum_network_cards: NotRequired[int]
    default_network_card_index: NotRequired[int]
    network_cards: NotRequired[list[NetworkCardInfoDict]]
    ipv4_addresses_per_interface: NotRequired[int]
    ipv6_addresses_per_interface: NotRequired[int]
    ipv6_supported: NotRequired[bool]
    ena_support: NotRequired[EnaSupportOrStr]
    efa_supported: NotRequired[bool]
    efa_info: NotRequired[EfaInfoDict]
    encryption_in_transit_supported: NotRequired[bool]
    ena_srd_supported: NotRequired[bool]
    bandwidth_weightings: NotRequired[list[BandwidthWeightingAmazonElasticComputeCloudOperationsApiOrStr]]
    flexible_ena_queues_support: NotRequired[FlexibleEnaQueuesSupportOrStr]
    connection_tracking_configuration: NotRequired[DefaultConnectionTrackingConfigurationDict]
    secondary_network_supported: NotRequired[bool]
    maximum_secondary_network_interfaces: NotRequired[int]
    ipv4_addresses_per_secondary_interface: NotRequired[int]
