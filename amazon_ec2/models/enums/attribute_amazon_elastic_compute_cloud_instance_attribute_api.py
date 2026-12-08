from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeAmazonElasticComputeCloudInstanceAttributeApi(str, Enum):
    """The instance attribute. Note that the enaSupport attribute is not supported."""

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


AttributeAmazonElasticComputeCloudInstanceAttributeApiOrStr: TypeAlias = Annotated[
    AttributeAmazonElasticComputeCloudInstanceAttributeApi | str,
    open_enum_validator(AttributeAmazonElasticComputeCloudInstanceAttributeApi),
]
