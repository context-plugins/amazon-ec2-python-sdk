from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AwsService(str, Enum):
    """Limits which service in Amazon Web Services that the pool can be used in. "ec2", for example, allows users to use
    space for Elastic IP addresses and VPCs."""

    EC2 = "ec2"
    GLOBAL_SERVICES = "global-services"

    __str__ = str.__str__


AwsServiceOrStr: TypeAlias = Annotated[AwsService | str, open_enum_validator(AwsService)]
