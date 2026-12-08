from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_id_group_pair import UserIdGroupPair, UserIdGroupPairDict


class StaleIpPermission(SdkBaseModel):
    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is
    the ICMP type or -1 (all ICMP types)."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """The IP protocol name (tcp, udp, icmp, icmpv6) or number (see Protocol Numbers)."""

    ip_ranges: Optional[list[str]] = Field(default=UNSET, alias="IpRanges")
    """The IP ranges. Not applicable for stale security group rules."""

    prefix_list_ids: Optional[list[str]] = Field(default=UNSET, alias="PrefixListIds")
    """The prefix list IDs. Not applicable for stale security group rules."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the
    ICMP code or -1 (all ICMP codes)."""

    user_id_group_pairs: Optional[list[UserIdGroupPair]] = Field(default=UNSET, alias="UserIdGroupPairs")
    """The security group pairs. Returns the ID of the referenced security group and VPC, and the ID and status of the
    VPC peering connection."""


class StaleIpPermissionDict(TypedDict):
    from_port: NotRequired[int]
    ip_protocol: NotRequired[str]
    ip_ranges: NotRequired[list[str]]
    prefix_list_ids: NotRequired[list[str]]
    to_port: NotRequired[int]
    user_id_group_pairs: NotRequired[list[UserIdGroupPairDict]]
