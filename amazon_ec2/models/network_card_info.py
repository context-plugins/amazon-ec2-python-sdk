from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interface_type_amazon_elastic_compute_cloud_operations_api import (
    InterfaceTypeAmazonElasticComputeCloudOperationsApiOrStr,
)


class NetworkCardInfo(SdkBaseModel):
    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""

    network_performance: Optional[str] = Field(default=UNSET, alias="NetworkPerformance")
    """The network performance of the network card."""

    maximum_network_interfaces: Optional[int] = Field(default=UNSET, alias="MaximumNetworkInterfaces")
    """The maximum number of network interfaces for the network card."""

    additional_flexible_network_interfaces: Optional[int] = Field(
        default=UNSET, alias="AdditionalFlexibleNetworkInterfaces"
    )
    """The number of additional network interfaces that can be attached to an instance when using flexible Elastic
    Network Adapter (ENA) queues. This number is in addition to the base number specified by
    maximumNetworkInterfaces."""

    baseline_bandwidth_in_gbps: Optional[float] = Field(default=UNSET, alias="BaselineBandwidthInGbps")
    """The baseline network performance of the network card, in Gbps."""

    peak_bandwidth_in_gbps: Optional[float] = Field(default=UNSET, alias="PeakBandwidthInGbps")
    """The peak (burst) network performance of the network card, in Gbps."""

    default_ena_queue_count_per_interface: Optional[int] = Field(
        default=UNSET, alias="DefaultEnaQueueCountPerInterface"
    )
    """The default number of the ENA queues for each interface."""

    maximum_ena_queue_count: Optional[int] = Field(default=UNSET, alias="MaximumEnaQueueCount")
    """The maximum number of the ENA queues."""

    maximum_ena_queue_count_per_interface: Optional[int] = Field(
        default=UNSET, alias="MaximumEnaQueueCountPerInterface"
    )
    """The maximum number of the ENA queues for each interface."""

    interface_types: Optional[list[InterfaceTypeAmazonElasticComputeCloudOperationsApiOrStr]] = Field(
        default=UNSET, alias="InterfaceTypes"
    )
    """The supported interface types for the network card."""


class NetworkCardInfoDict(TypedDict):
    network_card_index: NotRequired[int]
    network_performance: NotRequired[str]
    maximum_network_interfaces: NotRequired[int]
    additional_flexible_network_interfaces: NotRequired[int]
    baseline_bandwidth_in_gbps: NotRequired[float]
    peak_bandwidth_in_gbps: NotRequired[float]
    default_ena_queue_count_per_interface: NotRequired[int]
    maximum_ena_queue_count: NotRequired[int]
    maximum_ena_queue_count_per_interface: NotRequired[int]
    interface_types: NotRequired[list[InterfaceTypeAmazonElasticComputeCloudOperationsApiOrStr]]
