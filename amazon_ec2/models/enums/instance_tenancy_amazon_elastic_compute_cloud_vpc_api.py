from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceTenancyAmazonElasticComputeCloudVpcApi(str, Enum):
    """The tenancy options for instances launched into the VPC. For default, instances are launched with shared tenancy
    by default. You can launch instances with any tenancy into a shared tenancy VPC. For dedicated, instances are
    launched as dedicated tenancy instances by default. You can only launch instances with a tenancy of dedicated or
    host into a dedicated tenancy VPC. Important: The host value cannot be used with this parameter. Use the default or
    dedicated values only. Default: default"""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


InstanceTenancyAmazonElasticComputeCloudVpcApiOrStr: TypeAlias = Annotated[
    InstanceTenancyAmazonElasticComputeCloudVpcApi | str,
    open_enum_validator(InstanceTenancyAmazonElasticComputeCloudVpcApi),
]
