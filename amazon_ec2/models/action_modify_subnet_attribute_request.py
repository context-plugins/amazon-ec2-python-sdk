from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .enums.private_dns_hostname_type_on_launch import PrivateDnsHostnameTypeOnLaunchOrStr


class ActionModifySubnetAttributeRequest(SdkBaseModel):
    action: Literal["ModifySubnetAttribute"] = Field(default="ModifySubnetAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    assign_ipv6_address_on_creation: Optional[AttributeBooleanValue] = Field(
        default=UNSET, alias="AssignIpv6AddressOnCreation"
    )
    map_public_ip_on_launch: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="MapPublicIpOnLaunch")
    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet."""

    map_customer_owned_ip_on_launch: Optional[AttributeBooleanValue] = Field(
        default=UNSET, alias="MapCustomerOwnedIpOnLaunch"
    )
    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """The customer-owned IPv4 address pool associated with the subnet. You must set this value when you specify true
    for MapCustomerOwnedIpOnLaunch."""

    enable_dns64: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnableDns64")
    private_dns_hostname_type_on_launch: Optional[PrivateDnsHostnameTypeOnLaunchOrStr] = Field(
        default=UNSET, alias="PrivateDnsHostnameTypeOnLaunch"
    )
    """The type of hostname to assign to instances in the subnet at launch. For IPv4-only and dual-stack (IPv4 and IPv6)
    subnets, an instance DNS name can be based on the instance IPv4 address (ip-name) or the instance ID
    (resource-name). For IPv6 only subnets, an instance DNS name must be based on the instance ID (resource-name)."""

    enable_resource_name_dns_a_record_on_launch: Optional[AttributeBooleanValue] = Field(
        default=UNSET, alias="EnableResourceNameDnsARecordOnLaunch"
    )
    enable_resource_name_dns_aaaa_record_on_launch: Optional[AttributeBooleanValue] = Field(
        default=UNSET, alias="EnableResourceNameDnsAAAARecordOnLaunch"
    )
    enable_lni_at_device_index: Optional[int] = Field(default=UNSET, alias="EnableLniAtDeviceIndex")
    """Indicates the device position for local network interfaces in this subnet. For example, 1 indicates local network
    interfaces in this subnet are the secondary network interface (eth1). A local network interface cannot be the
    primary network interface (eth0)."""

    disable_lni_at_device_index: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="DisableLniAtDeviceIndex")


class ActionModifySubnetAttributeRequestDict(TypedDict):
    action: Literal["ModifySubnetAttribute"]
    version: Literal["2016-11-15"]
    assign_ipv6_address_on_creation: NotRequired[AttributeBooleanValueDict]
    map_public_ip_on_launch: NotRequired[AttributeBooleanValueDict]
    subnet_id: str
    map_customer_owned_ip_on_launch: NotRequired[AttributeBooleanValueDict]
    customer_owned_ipv4_pool: NotRequired[str]
    enable_dns64: NotRequired[AttributeBooleanValueDict]
    private_dns_hostname_type_on_launch: NotRequired[PrivateDnsHostnameTypeOnLaunchOrStr]
    enable_resource_name_dns_a_record_on_launch: NotRequired[AttributeBooleanValueDict]
    enable_resource_name_dns_aaaa_record_on_launch: NotRequired[AttributeBooleanValueDict]
    enable_lni_at_device_index: NotRequired[int]
    disable_lni_at_device_index: NotRequired[AttributeBooleanValueDict]
