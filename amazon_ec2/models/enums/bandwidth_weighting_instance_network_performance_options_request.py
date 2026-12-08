from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BandwidthWeightingInstanceNetworkPerformanceOptionsRequest(str, Enum):
    """Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows: default
    This option uses the standard bandwidth configuration for your instance type. vpc-1 This option boosts your
    networking baseline bandwidth and reduces your EBS baseline bandwidth. ebs-1 This option boosts your EBS baseline
    bandwidth and reduces your networking baseline bandwidth."""

    DEFAULT = "default"
    VPC_1 = "vpc-1"
    EBS_1 = "ebs-1"

    __str__ = str.__str__


BandwidthWeightingInstanceNetworkPerformanceOptionsRequestOrStr: TypeAlias = Annotated[
    BandwidthWeightingInstanceNetworkPerformanceOptionsRequest | str,
    open_enum_validator(BandwidthWeightingInstanceNetworkPerformanceOptionsRequest),
]
