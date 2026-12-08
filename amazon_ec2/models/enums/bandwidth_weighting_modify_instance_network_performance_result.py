from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BandwidthWeightingModifyInstanceNetworkPerformanceResult(str, Enum):
    """Contains the updated configuration for bandwidth weighting on the specified instance."""

    DEFAULT = "default"
    VPC_1 = "vpc-1"
    EBS_1 = "ebs-1"

    __str__ = str.__str__


BandwidthWeightingModifyInstanceNetworkPerformanceResultOrStr: TypeAlias = Annotated[
    BandwidthWeightingModifyInstanceNetworkPerformanceResult | str,
    open_enum_validator(BandwidthWeightingModifyInstanceNetworkPerformanceResult),
]
