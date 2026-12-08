from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .launch_permission import LaunchPermission, LaunchPermissionDict
from .product_code import ProductCode, ProductCodeDict


class ImageAttribute(SdkBaseModel):
    description: Optional[AttributeValue] = Field(default=UNSET, alias="Description")
    kernel_id: Optional[AttributeValue] = Field(default=UNSET, alias="KernelId")
    ramdisk_id: Optional[AttributeValue] = Field(default=UNSET, alias="RamdiskId")
    sriov_net_support: Optional[AttributeValue] = Field(default=UNSET, alias="SriovNetSupport")
    boot_mode: Optional[AttributeValue] = Field(default=UNSET, alias="BootMode")
    tpm_support: Optional[AttributeValue] = Field(default=UNSET, alias="TpmSupport")
    uefi_data: Optional[AttributeValue] = Field(default=UNSET, alias="UefiData")
    last_launched_time: Optional[AttributeValue] = Field(default=UNSET, alias="LastLaunchedTime")
    imds_support: Optional[AttributeValue] = Field(default=UNSET, alias="ImdsSupport")
    deregistration_protection: Optional[AttributeValue] = Field(default=UNSET, alias="DeregistrationProtection")
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI."""

    launch_permissions: Optional[list[LaunchPermission]] = Field(default=UNSET, alias="LaunchPermissions")
    """The launch permissions."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mapping entries."""


class ImageAttributeDict(TypedDict):
    description: NotRequired[AttributeValueDict]
    kernel_id: NotRequired[AttributeValueDict]
    ramdisk_id: NotRequired[AttributeValueDict]
    sriov_net_support: NotRequired[AttributeValueDict]
    boot_mode: NotRequired[AttributeValueDict]
    tpm_support: NotRequired[AttributeValueDict]
    uefi_data: NotRequired[AttributeValueDict]
    last_launched_time: NotRequired[AttributeValueDict]
    imds_support: NotRequired[AttributeValueDict]
    deregistration_protection: NotRequired[AttributeValueDict]
    image_id: NotRequired[str]
    launch_permissions: NotRequired[list[LaunchPermissionDict]]
    product_codes: NotRequired[list[ProductCodeDict]]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
