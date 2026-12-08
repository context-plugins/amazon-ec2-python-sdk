from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoProvisionZones(str, Enum):
    """For regional NAT gateways only: Indicates whether Amazon Web Services automatically manages AZ coverage. When
    enabled, the NAT gateway associates EIPs in all AZs where your VPC has subnets to handle outbound NAT traffic,
    expands to new AZs when you create subnets there, and retracts from AZs where you've removed all subnets. When
    disabled, you must manually manage which AZs the NAT gateway supports and their corresponding EIPs. A regional NAT
    gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing
    redundancy, scalability and availability acros"""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AutoProvisionZonesOrStr: TypeAlias = Annotated[AutoProvisionZones | str, open_enum_validator(AutoProvisionZones)]
