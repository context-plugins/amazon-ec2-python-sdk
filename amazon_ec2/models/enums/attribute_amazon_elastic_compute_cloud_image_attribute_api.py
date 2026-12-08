from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeAmazonElasticComputeCloudImageAttributeApi(str, Enum):
    """The AMI attribute. Note: The blockDeviceMapping attribute is deprecated. Using this attribute returns the
    Client.AuthFailure error. To get information about the block device mappings for an AMI, describe the image
    instead."""

    DESCRIPTION = "description"
    KERNEL = "kernel"
    RAMDISK = "ramdisk"
    LAUNCH_PERMISSION = "launchPermission"
    PRODUCT_CODES = "productCodes"
    BLOCK_DEVICE_MAPPING = "blockDeviceMapping"
    SRIOV_NET_SUPPORT = "sriovNetSupport"
    BOOT_MODE = "bootMode"
    TPM_SUPPORT = "tpmSupport"
    UEFI_DATA = "uefiData"
    LAST_LAUNCHED_TIME = "lastLaunchedTime"
    IMDS_SUPPORT = "imdsSupport"
    DEREGISTRATION_PROTECTION = "deregistrationProtection"

    __str__ = str.__str__


AttributeAmazonElasticComputeCloudImageAttributeApiOrStr: TypeAlias = Annotated[
    AttributeAmazonElasticComputeCloudImageAttributeApi | str,
    open_enum_validator(AttributeAmazonElasticComputeCloudImageAttributeApi),
]
