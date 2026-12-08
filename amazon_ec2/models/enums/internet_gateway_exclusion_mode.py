from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InternetGatewayExclusionMode(str, Enum):
    """The exclusion mode for internet gateway traffic. allow-bidirectional: Allow all internet traffic to and from the
    excluded VPCs and subnets. allow-egress: Allow outbound internet traffic from the excluded VPCs and subnets. Block
    inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to
    Bidirectional."""

    ALLOW_BIDIRECTIONAL = "allow-bidirectional"
    ALLOW_EGRESS = "allow-egress"

    __str__ = str.__str__


InternetGatewayExclusionModeOrStr: TypeAlias = Annotated[
    InternetGatewayExclusionMode | str, open_enum_validator(InternetGatewayExclusionMode)
]
