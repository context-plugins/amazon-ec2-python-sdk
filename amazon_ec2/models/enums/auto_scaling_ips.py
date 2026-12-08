from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoScalingIps(str, Enum):
    """For regional NAT gateways only: Indicates whether Amazon Web Services automatically allocates additional Elastic
    IP addresses (EIPs) in an AZ when the NAT gateway needs more ports due to increased concurrent connections to a
    single destination from that AZ. For more information, see Regional NAT gateways for automatic multi-AZ expansion in
    the Amazon VPC User Guide."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AutoScalingIpsOrStr: TypeAlias = Annotated[AutoScalingIps | str, open_enum_validator(AutoScalingIps)]
