from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.secondary_interface_type import SecondaryInterfaceTypeOrStr
from .enums.secondary_network_type import SecondaryNetworkTypeOrStr
from .enums.status_secondary_interface import StatusSecondaryInterfaceOrStr
from .secondary_interface_attachment import SecondaryInterfaceAttachment, SecondaryInterfaceAttachmentDict
from .secondary_interface_ipv4_address import SecondaryInterfaceIpv4Address, SecondaryInterfaceIpv4AddressDict
from .tag_model import TagModel, TagModelDict


class SecondaryInterface(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the secondary interface."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone of the secondary interface."""

    attachment: Optional[SecondaryInterfaceAttachment] = Field(default=UNSET, alias="Attachment")
    mac_address: Optional[str] = Field(default=UNSET, alias="MacAddress")
    """The MAC address of the secondary interface."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the secondary interface."""

    private_ipv4_addresses: Optional[list[SecondaryInterfaceIpv4Address]] = Field(
        default=UNSET, alias="PrivateIpv4Addresses"
    )
    """The private IPv4 addresses associated with the secondary interface."""

    secondary_interface_id: Optional[str] = Field(default=UNSET, alias="SecondaryInterfaceId")
    """The ID of the secondary interface."""

    secondary_interface_arn: Optional[str] = Field(default=UNSET, alias="SecondaryInterfaceArn")
    """The Amazon Resource Name (ARN) of the secondary interface."""

    secondary_interface_type: Optional[SecondaryInterfaceTypeOrStr] = Field(
        default=UNSET, alias="SecondaryInterfaceType"
    )
    """The type of secondary interface."""

    secondary_subnet_id: Optional[str] = Field(default=UNSET, alias="SecondarySubnetId")
    """The ID of the secondary subnet."""

    secondary_network_id: Optional[str] = Field(default=UNSET, alias="SecondaryNetworkId")
    """The ID of the secondary network."""

    secondary_network_type: Optional[SecondaryNetworkTypeOrStr] = Field(default=UNSET, alias="SecondaryNetworkType")
    """The type of the secondary network."""

    source_dest_check: Optional[bool] = Field(default=UNSET, alias="SourceDestCheck")
    """Indicates whether source/destination checking is enabled."""

    status: Optional[StatusSecondaryInterfaceOrStr] = Field(default=UNSET, alias="Status")
    """The status of the secondary interface."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the secondary interface."""


class SecondaryInterfaceDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    attachment: NotRequired[SecondaryInterfaceAttachmentDict]
    mac_address: NotRequired[str]
    owner_id: NotRequired[str]
    private_ipv4_addresses: NotRequired[list[SecondaryInterfaceIpv4AddressDict]]
    secondary_interface_id: NotRequired[str]
    secondary_interface_arn: NotRequired[str]
    secondary_interface_type: NotRequired[SecondaryInterfaceTypeOrStr]
    secondary_subnet_id: NotRequired[str]
    secondary_network_id: NotRequired[str]
    secondary_network_type: NotRequired[SecondaryNetworkTypeOrStr]
    source_dest_check: NotRequired[bool]
    status: NotRequired[StatusSecondaryInterfaceOrStr]
    tags: NotRequired[list[TagModelDict]]
