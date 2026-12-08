from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interface_type import InterfaceTypeOrStr
from .enums.status_instance_secondary_interface import StatusInstanceSecondaryInterfaceOrStr
from .instance_secondary_interface_attachment import (
    InstanceSecondaryInterfaceAttachment,
    InstanceSecondaryInterfaceAttachmentDict,
)
from .instance_secondary_interface_private_ip_address import (
    InstanceSecondaryInterfacePrivateIpAddress,
    InstanceSecondaryInterfacePrivateIpAddressDict,
)


class InstanceSecondaryInterface(SdkBaseModel):
    attachment: Optional[InstanceSecondaryInterfaceAttachment] = Field(default=UNSET, alias="Attachment")
    mac_address: Optional[str] = Field(default=UNSET, alias="MacAddress")
    """The MAC address of the secondary interface."""

    secondary_interface_id: Optional[str] = Field(default=UNSET, alias="SecondaryInterfaceId")
    """The ID of the secondary interface."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the secondary interface."""

    private_ip_addresses: Optional[list[InstanceSecondaryInterfacePrivateIpAddress]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """The private IPv4 addresses associated with the secondary interface."""

    source_dest_check: Optional[bool] = Field(default=UNSET, alias="SourceDestCheck")
    """Indicates whether source/destination checking is enabled."""

    status: Optional[StatusInstanceSecondaryInterfaceOrStr] = Field(default=UNSET, alias="Status")
    """The status of the secondary interface."""

    secondary_subnet_id: Optional[str] = Field(default=UNSET, alias="SecondarySubnetId")
    """The ID of the secondary subnet."""

    secondary_network_id: Optional[str] = Field(default=UNSET, alias="SecondaryNetworkId")
    """The ID of the secondary network."""

    interface_type: Optional[InterfaceTypeOrStr] = Field(default=UNSET, alias="InterfaceType")
    """The type of secondary interface."""


class InstanceSecondaryInterfaceDict(TypedDict):
    attachment: NotRequired[InstanceSecondaryInterfaceAttachmentDict]
    mac_address: NotRequired[str]
    secondary_interface_id: NotRequired[str]
    owner_id: NotRequired[str]
    private_ip_addresses: NotRequired[list[InstanceSecondaryInterfacePrivateIpAddressDict]]
    source_dest_check: NotRequired[bool]
    status: NotRequired[StatusInstanceSecondaryInterfaceOrStr]
    secondary_subnet_id: NotRequired[str]
    secondary_network_id: NotRequired[str]
    interface_type: NotRequired[InterfaceTypeOrStr]
