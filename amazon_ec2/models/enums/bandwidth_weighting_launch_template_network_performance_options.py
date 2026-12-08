from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BandwidthWeightingLaunchTemplateNetworkPerformanceOptions(str, Enum):
    """When you configure network bandwidth weighting, you can boost baseline bandwidth for either networking or EBS by
    up to 25%. The total available baseline bandwidth for your instance remains the same. The default option uses the
    standard bandwidth configuration for your instance type."""

    DEFAULT = "default"
    VPC_1 = "vpc-1"
    EBS_1 = "ebs-1"

    __str__ = str.__str__


BandwidthWeightingLaunchTemplateNetworkPerformanceOptionsOrStr: TypeAlias = Annotated[
    BandwidthWeightingLaunchTemplateNetworkPerformanceOptions | str,
    open_enum_validator(BandwidthWeightingLaunchTemplateNetworkPerformanceOptions),
]
