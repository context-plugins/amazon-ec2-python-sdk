from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interface_type_launch_template_instance_secondary_interface_specification import (
    InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecificationOrStr,
)
from .secondary_interface_private_ip_address_specification import (
    SecondaryInterfacePrivateIpAddressSpecification,
    SecondaryInterfacePrivateIpAddressSpecificationDict,
)


class LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the secondary interface is deleted when the instance is terminated. The only supported value
    for this field is true."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The device index for the secondary interface attachment."""

    private_ip_addresses: Optional[list[SecondaryInterfacePrivateIpAddressSpecification]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """The private IPv4 addresses to assign to the secondary interface. If you specify privateIpAddresses you cannot
    specify privateIpAddressCount"""

    private_ip_address_count: Optional[int] = Field(default=UNSET, alias="PrivateIpAddressCount")
    """The number of private IPv4 addresses to assign to the secondary interface. If you specify privateIpAddressCount
    you cannot specify privateIpAddresses"""

    secondary_subnet_id: Optional[str] = Field(default=UNSET, alias="SecondarySubnetId")
    """The ID of the secondary subnet."""

    interface_type: Optional[InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecificationOrStr] = Field(
        default=UNSET, alias="InterfaceType"
    )
    """The type of secondary interface."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""


class LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    delete_on_termination: NotRequired[bool]
    device_index: NotRequired[int]
    private_ip_addresses: NotRequired[list[SecondaryInterfacePrivateIpAddressSpecificationDict]]
    private_ip_address_count: NotRequired[int]
    secondary_subnet_id: NotRequired[str]
    interface_type: NotRequired[InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecificationOrStr]
    network_card_index: NotRequired[int]
