from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeVariantJpnznk(str, Enum):
    """The name of the attribute to modify. When changing the instance type: If the original instance type is configured
    for configurable bandwidth, and the desired instance type doesn't support configurable bandwidth, first set the
    existing bandwidth configuration to default using the ModifyInstanceNetworkPerformanceOptions operation. You can
    modify the following attributes only: disableApiTermination | instanceType | kernel | ramdisk |
    instanceInitiatedShutdownBehavior | blockDeviceMapping | userData | sourceDestCheck | groupSet | ebsOptimized |
    sriovNetSupport | enaSupport | nvmeSupport | disableA"""

    INSTANCE_TYPE = "instanceType"
    KERNEL = "kernel"
    RAMDISK = "ramdisk"
    USER_DATA = "userData"
    DISABLE_API_TERMINATION = "disableApiTermination"
    INSTANCE_INITIATED_SHUTDOWN_BEHAVIOR = "instanceInitiatedShutdownBehavior"
    ROOT_DEVICE_NAME = "rootDeviceName"
    BLOCK_DEVICE_MAPPING = "blockDeviceMapping"
    PRODUCT_CODES = "productCodes"
    SOURCE_DEST_CHECK = "sourceDestCheck"
    GROUP_SET = "groupSet"
    EBS_OPTIMIZED = "ebsOptimized"
    SRIOV_NET_SUPPORT = "sriovNetSupport"
    ENA_SUPPORT = "enaSupport"
    ENCLAVE_OPTIONS = "enclaveOptions"
    DISABLE_API_STOP = "disableApiStop"

    __str__ = str.__str__


AttributeVariantJpnznkOrStr: TypeAlias = Annotated[
    AttributeVariantJpnznk | str, open_enum_validator(AttributeVariantJpnznk)
]
