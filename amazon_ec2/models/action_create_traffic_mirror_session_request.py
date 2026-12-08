from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTrafficMirrorSessionRequest(SdkBaseModel):
    action: Literal["CreateTrafficMirrorSession"] = Field(default="CreateTrafficMirrorSession", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the source network interface."""

    traffic_mirror_target_id: str = Field(alias="TrafficMirrorTargetId")
    """The ID of the Traffic Mirror target."""

    traffic_mirror_filter_id: str = Field(alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""

    packet_length: Optional[int] = Field(default=UNSET, alias="PacketLength")
    """The number of bytes in each packet to mirror. These are bytes after the VXLAN header. Do not specify this
    parameter when you want to mirror the entire packet. To mirror a subset of the packet, set this to the length (in
    bytes) that you want to mirror. For example, if you set this value to 100, then the first 100 bytes that meet the
    filter criteria are copied to the target. If you do not want to mirror the entire packet, use the PacketLength
    parameter to specify the number of bytes in each packet to mirror. For sessions with Network Load Balancer (NLB)
    Traffic Mirror targets the default PacketL"""

    session_number: int = Field(alias="SessionNumber")
    """The session number determines the order in which sessions are evaluated when an interface is used by multiple
    sessions. The first session with a matching filter is the one that mirrors the packets. Valid values are 1-32766."""

    virtual_network_id: Optional[int] = Field(default=UNSET, alias="VirtualNetworkId")
    """The VXLAN ID for the Traffic Mirror session. For more information about the VXLAN protocol, see RFC 7348. If you
    do not specify a VirtualNetworkId, an account-wide unique ID is chosen at random."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror session."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to a Traffic Mirror session."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class ActionCreateTrafficMirrorSessionRequestDict(TypedDict):
    action: Literal["CreateTrafficMirrorSession"]
    version: Literal["2016-11-15"]
    network_interface_id: str
    traffic_mirror_target_id: str
    traffic_mirror_filter_id: str
    packet_length: NotRequired[int]
    session_number: int
    virtual_network_id: NotRequired[int]
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
