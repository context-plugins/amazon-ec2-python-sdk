from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicIpSource(str, Enum):
    """The IP address source for pools in the public scope. Only used for provisioning IP address CIDRs to pools in the
    public scope. Default is byoip. For more information, see Create IPv6 pools in the Amazon VPC IPAM User Guide. By
    default, you can add only one Amazon-provided IPv6 CIDR block to a top-level IPv6 pool if PublicIpSource is amazon.
    For information on increasing the default limit, see Quotas for your IPAM in the Amazon VPC IPAM User Guide."""

    AMAZON = "amazon"
    BYOIP = "byoip"

    __str__ = str.__str__


PublicIpSourceOrStr: TypeAlias = Annotated[PublicIpSource | str, open_enum_validator(PublicIpSource)]
