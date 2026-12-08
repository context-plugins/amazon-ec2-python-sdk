from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .attribute_value import AttributeValue, AttributeValueDict
from .connection_tracking_specification_request import (
    ConnectionTrackingSpecificationRequest,
    ConnectionTrackingSpecificationRequestDict,
)
from .ena_srd_specification import EnaSrdSpecification, EnaSrdSpecificationDict
from .network_interface_attachment_changes import (
    NetworkInterfaceAttachmentChanges,
    NetworkInterfaceAttachmentChangesDict,
)


class ActionModifyNetworkInterfaceAttributeRequest(SdkBaseModel):
    action: Literal["ModifyNetworkInterfaceAttribute"] = Field(
        default="ModifyNetworkInterfaceAttribute", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    ena_srd_specification: Optional[EnaSrdSpecification] = Field(default=UNSET, alias="EnaSrdSpecification")
    enable_primary_ipv6: Optional[bool] = Field(default=UNSET, alias="EnablePrimaryIpv6")
    """If you’re modifying a network interface in a dual-stack or IPv6-only subnet, you have the option to assign a
    primary IPv6 IP address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled
    to use a primary IPv6 address. Use this option if the instance that this ENI will be attached to relies on its IPv6
    address not changing. Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached
    to your instance to be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you
    cannot disable it. When you ena"""

    connection_tracking_specification: Optional[ConnectionTrackingSpecificationRequest] = Field(
        default=UNSET, alias="ConnectionTrackingSpecification"
    )
    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Indicates whether to assign a public IPv4 address to a network interface. This option can be enabled for any
    network interface but will only apply to the primary network interface (eth0)."""

    associated_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="AssociatedSubnetIds")
    """A list of subnet IDs to associate with the network interface."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    description: Optional[AttributeValue] = Field(default=UNSET, alias="Description")
    source_dest_check: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="SourceDestCheck")
    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """Changes the security groups for the network interface. The new set of groups you specify replaces the current
    set. You must specify at least one group, even if it's just the default security group in the VPC. You must specify
    the ID of the security group, not the name."""

    attachment: Optional[NetworkInterfaceAttachmentChanges] = Field(default=UNSET, alias="Attachment")


class ActionModifyNetworkInterfaceAttributeRequestDict(TypedDict):
    action: Literal["ModifyNetworkInterfaceAttribute"]
    version: Literal["2016-11-15"]
    ena_srd_specification: NotRequired[EnaSrdSpecificationDict]
    enable_primary_ipv6: NotRequired[bool]
    connection_tracking_specification: NotRequired[ConnectionTrackingSpecificationRequestDict]
    associate_public_ip_address: NotRequired[bool]
    associated_subnet_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    network_interface_id: str
    description: NotRequired[AttributeValueDict]
    source_dest_check: NotRequired[AttributeBooleanValueDict]
    groups: NotRequired[list[str]]
    attachment: NotRequired[NetworkInterfaceAttachmentChangesDict]
