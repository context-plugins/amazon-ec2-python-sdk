from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configuration_state_amazon_elastic_compute_cloud_operations_api import (
    ConfigurationStateAmazonElasticComputeCloudOperationsApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class ServiceLinkVirtualInterface(SdkBaseModel):
    service_link_virtual_interface_id: Optional[str] = Field(default=UNSET, alias="ServiceLinkVirtualInterfaceId")
    """The ID of the service link virtual interface."""

    service_link_virtual_interface_arn: Optional[str] = Field(default=UNSET, alias="ServiceLinkVirtualInterfaceArn")
    """The Amazon Resource Number (ARN) for the service link virtual interface."""

    outpost_id: Optional[str] = Field(default=UNSET, alias="OutpostId")
    """The Outpost ID for the service link virtual interface."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Outpost Amazon Resource Number (ARN) for the service link virtual interface."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the service link virtual interface.."""

    local_address: Optional[str] = Field(default=UNSET, alias="LocalAddress")
    """The IPv4 address assigned to the local gateway virtual interface on the Outpost side."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The IPv4 peer address for the service link virtual interface."""

    peer_bgp_asn: Optional[int] = Field(default=UNSET, alias="PeerBgpAsn")
    """The ASN for the Border Gateway Protocol (BGP) associated with the service link virtual interface."""

    vlan: Optional[int] = Field(default=UNSET, alias="Vlan")
    """The virtual local area network for the service link virtual interface."""

    outpost_lag_id: Optional[str] = Field(default=UNSET, alias="OutpostLagId")
    """The link aggregation group (LAG) ID for the service link virtual interface."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the service link virtual interface."""

    configuration_state: Optional[ConfigurationStateAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="ConfigurationState"
    )
    """The current state of the service link virtual interface."""


class ServiceLinkVirtualInterfaceDict(TypedDict):
    service_link_virtual_interface_id: NotRequired[str]
    service_link_virtual_interface_arn: NotRequired[str]
    outpost_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    owner_id: NotRequired[str]
    local_address: NotRequired[str]
    peer_address: NotRequired[str]
    peer_bgp_asn: NotRequired[int]
    vlan: NotRequired[int]
    outpost_lag_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    configuration_state: NotRequired[ConfigurationStateAmazonElasticComputeCloudOperationsApiOrStr]
