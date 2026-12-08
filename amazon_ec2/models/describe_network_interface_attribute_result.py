from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .attribute_value import AttributeValue, AttributeValueDict
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .network_interface_attachment import NetworkInterfaceAttachment, NetworkInterfaceAttachmentDict


class DescribeNetworkInterfaceAttributeResult(SdkBaseModel):
    attachment: Optional[NetworkInterfaceAttachment] = Field(default=UNSET, alias="Attachment")
    description: Optional[AttributeValue] = Field(default=UNSET, alias="Description")
    groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """The security groups associated with the network interface."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    source_dest_check: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="SourceDestCheck")
    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Indicates whether to assign a public IPv4 address to a network interface. This option can be enabled for any
    network interface but will only apply to the primary network interface (eth0)."""


class DescribeNetworkInterfaceAttributeResultDict(TypedDict):
    attachment: NotRequired[NetworkInterfaceAttachmentDict]
    description: NotRequired[AttributeValueDict]
    groups: NotRequired[list[GroupIdentifierDict]]
    network_interface_id: NotRequired[str]
    source_dest_check: NotRequired[AttributeBooleanValueDict]
    associate_public_ip_address: NotRequired[bool]
