from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicIpSourceIpamPool(str, Enum):
    """The IP address source for pools in the public scope. Only used for provisioning IP address CIDRs to pools in the
    public scope. Default is BYOIP. For more information, see Create IPv6 pools in the Amazon VPC IPAM User Guide. By
    default, you can add only one Amazon-provided IPv6 CIDR block to a top-level IPv6 pool. For information on
    increasing the default limit, see Quotas for your IPAM in the Amazon VPC IPAM User Guide."""

    AMAZON = "amazon"
    BYOIP = "byoip"

    __str__ = str.__str__


PublicIpSourceIpamPoolOrStr: TypeAlias = Annotated[
    PublicIpSourceIpamPool | str, open_enum_validator(PublicIpSourceIpamPool)
]
