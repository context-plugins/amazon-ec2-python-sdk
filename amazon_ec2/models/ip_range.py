from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpRange(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the security group rule that references this IPv4 address range. Constraints: Up to 255
    characters in length. Allowed characters are a-z, A-Z, 0-9, spaces, and ._-:/()#,@[]+=&;{}!$*"""

    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """The IPv4 address range. You can either specify a CIDR block or a source security group, not both. To specify a
    single IPv4 address, use the /32 prefix length. Amazon Web Services canonicalizes IPv4 and IPv6 CIDRs. For example,
    if you specify 100.68.0.18/18 for the CIDR block, Amazon Web Services canonicalizes the CIDR block to 100.68.0.0/18.
    Any subsequent DescribeSecurityGroups and DescribeSecurityGroupRules calls will return the canonicalized form of the
    CIDR block. Additionally, if you attempt to add another rule with the non-canonical form of the CIDR (such as
    100.68.0.18/18) and there is"""


class IpRangeDict(TypedDict):
    description: NotRequired[str]
    cidr_ip: NotRequired[str]
