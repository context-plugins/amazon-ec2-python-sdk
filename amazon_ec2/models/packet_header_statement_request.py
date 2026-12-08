from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_network_insights_access_scope_api import (
    ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApiOrStr,
)


class PacketHeaderStatementRequest(SdkBaseModel):
    source_addresses: Optional[list[str]] = Field(default=UNSET, alias="SourceAddresses")
    """The source addresses."""

    destination_addresses: Optional[list[str]] = Field(default=UNSET, alias="DestinationAddresses")
    """The destination addresses."""

    source_ports: Optional[list[str]] = Field(default=UNSET, alias="SourcePorts")
    """The source ports."""

    destination_ports: Optional[list[str]] = Field(default=UNSET, alias="DestinationPorts")
    """The destination ports."""

    source_prefix_lists: Optional[list[str]] = Field(default=UNSET, alias="SourcePrefixLists")
    """The source prefix lists."""

    destination_prefix_lists: Optional[list[str]] = Field(default=UNSET, alias="DestinationPrefixLists")
    """The destination prefix lists."""

    protocols: Optional[list[ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApiOrStr]] = Field(
        default=UNSET, alias="Protocols"
    )
    """The protocols."""


class PacketHeaderStatementRequestDict(TypedDict):
    source_addresses: NotRequired[list[str]]
    destination_addresses: NotRequired[list[str]]
    source_ports: NotRequired[list[str]]
    destination_ports: NotRequired[list[str]]
    source_prefix_lists: NotRequired[list[str]]
    destination_prefix_lists: NotRequired[list[str]]
    protocols: NotRequired[list[ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApiOrStr]]
