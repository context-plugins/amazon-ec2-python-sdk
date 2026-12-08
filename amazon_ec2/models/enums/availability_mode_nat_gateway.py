from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AvailabilityModeNatGateway(str, Enum):
    """Indicates whether this is a zonal (single-AZ) or regional (multi-AZ) NAT gateway. A zonal NAT gateway is a NAT
    Gateway that provides redundancy and scalability within a single availability zone. A regional NAT gateway is a
    single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy,
    scalability and availability across all the AZs in a Region. For more information, see Regional NAT gateways for
    automatic multi-AZ expansion in the Amazon VPC User Guide."""

    ZONAL = "zonal"
    REGIONAL = "regional"

    __str__ = str.__str__


AvailabilityModeNatGatewayOrStr: TypeAlias = Annotated[
    AvailabilityModeNatGateway | str, open_enum_validator(AvailabilityModeNatGateway)
]
