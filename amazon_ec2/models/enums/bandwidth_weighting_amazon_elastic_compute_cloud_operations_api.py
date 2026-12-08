from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BandwidthWeightingAmazonElasticComputeCloudOperationsApi(str, Enum):
    DEFAULT = "default"
    VPC_1 = "vpc-1"
    EBS_1 = "ebs-1"

    __str__ = str.__str__


BandwidthWeightingAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    BandwidthWeightingAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(BandwidthWeightingAmazonElasticComputeCloudOperationsApi),
]
