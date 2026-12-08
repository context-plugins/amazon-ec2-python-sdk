from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RootDeviceTypeAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The root device type used by the AMI. The AMI can use an EBS volume or an instance store volume."""

    EBS = "ebs"
    INSTANCE_STORE = "instance-store"

    __str__ = str.__str__


RootDeviceTypeAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    RootDeviceTypeAmazonElasticComputeCloudInstancesApi | str,
    open_enum_validator(RootDeviceTypeAmazonElasticComputeCloudInstancesApi),
]
