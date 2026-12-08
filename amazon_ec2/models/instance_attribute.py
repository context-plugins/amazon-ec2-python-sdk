from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .attribute_value import AttributeValue, AttributeValueDict
from .enclave_options import EnclaveOptions, EnclaveOptionsDict
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .instance_block_device_mapping import InstanceBlockDeviceMapping, InstanceBlockDeviceMappingDict
from .product_code import ProductCode, ProductCodeDict


class InstanceAttribute(SdkBaseModel):
    block_device_mappings: Optional[list[InstanceBlockDeviceMapping]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """The block device mapping of the instance."""

    disable_api_termination: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="DisableApiTermination")
    ena_support: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnaSupport")
    enclave_options: Optional[EnclaveOptions] = Field(default=UNSET, alias="EnclaveOptions")
    ebs_optimized: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EbsOptimized")
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_initiated_shutdown_behavior: Optional[AttributeValue] = Field(
        default=UNSET, alias="InstanceInitiatedShutdownBehavior"
    )
    instance_type: Optional[AttributeValue] = Field(default=UNSET, alias="InstanceType")
    kernel_id: Optional[AttributeValue] = Field(default=UNSET, alias="KernelId")
    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes."""

    ramdisk_id: Optional[AttributeValue] = Field(default=UNSET, alias="RamdiskId")
    root_device_name: Optional[AttributeValue] = Field(default=UNSET, alias="RootDeviceName")
    source_dest_check: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="SourceDestCheck")
    sriov_net_support: Optional[AttributeValue] = Field(default=UNSET, alias="SriovNetSupport")
    user_data: Optional[AttributeValue] = Field(default=UNSET, alias="UserData")
    disable_api_stop: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="DisableApiStop")
    groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """The security groups associated with the instance."""


class InstanceAttributeDict(TypedDict):
    block_device_mappings: NotRequired[list[InstanceBlockDeviceMappingDict]]
    disable_api_termination: NotRequired[AttributeBooleanValueDict]
    ena_support: NotRequired[AttributeBooleanValueDict]
    enclave_options: NotRequired[EnclaveOptionsDict]
    ebs_optimized: NotRequired[AttributeBooleanValueDict]
    instance_id: NotRequired[str]
    instance_initiated_shutdown_behavior: NotRequired[AttributeValueDict]
    instance_type: NotRequired[AttributeValueDict]
    kernel_id: NotRequired[AttributeValueDict]
    product_codes: NotRequired[list[ProductCodeDict]]
    ramdisk_id: NotRequired[AttributeValueDict]
    root_device_name: NotRequired[AttributeValueDict]
    source_dest_check: NotRequired[AttributeBooleanValueDict]
    sriov_net_support: NotRequired[AttributeValueDict]
    user_data: NotRequired[AttributeValueDict]
    disable_api_stop: NotRequired[AttributeBooleanValueDict]
    groups: NotRequired[list[GroupIdentifierDict]]
