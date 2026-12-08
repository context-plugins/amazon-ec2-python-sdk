from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_range import IpRange, IpRangeDict
from .ipv6_range import Ipv6Range, Ipv6RangeDict
from .prefix_list_id import PrefixListId, PrefixListIdDict
from .user_id_group_pair import UserIdGroupPair, UserIdGroupPairDict


class IpPermission(SdkBaseModel):
    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """The IP protocol name (tcp, udp, icmp, icmpv6) or number (see Protocol Numbers). Use -1 to specify all protocols.
    When authorizing security group rules, specifying -1 or a protocol number other than tcp, udp, icmp, or icmpv6
    allows traffic on all ports, regardless of any port range you specify. For tcp, udp, and icmp, you must specify a
    port range. For icmpv6, the port range is optional; if you omit the port range, traffic for all types and codes is
    allowed."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is
    the ICMP type or -1 (all ICMP types)."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the
    ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP
    codes)."""

    user_id_group_pairs: Optional[list[UserIdGroupPair]] = Field(default=UNSET, alias="UserIdGroupPairs")
    """The security group and Amazon Web Services account ID pairs."""

    ip_ranges: Optional[list[IpRange]] = Field(default=UNSET, alias="IpRanges")
    """The IPv4 address ranges."""

    ipv6_ranges: Optional[list[Ipv6Range]] = Field(default=UNSET, alias="Ipv6Ranges")
    """The IPv6 address ranges."""

    prefix_list_ids: Optional[list[PrefixListId]] = Field(default=UNSET, alias="PrefixListIds")
    """The prefix list IDs."""


class IpPermissionDict(TypedDict):
    ip_protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    user_id_group_pairs: NotRequired[list[UserIdGroupPairDict]]
    ip_ranges: NotRequired[list[IpRangeDict]]
    ipv6_ranges: NotRequired[list[Ipv6RangeDict]]
    prefix_list_ids: NotRequired[list[PrefixListIdDict]]
