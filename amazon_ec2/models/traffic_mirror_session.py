from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TrafficMirrorSession(SdkBaseModel):
    traffic_mirror_session_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorSessionId")
    """The ID for the Traffic Mirror session."""

    traffic_mirror_target_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorTargetId")
    """The ID of the Traffic Mirror target."""

    traffic_mirror_filter_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the Traffic Mirror session's network interface."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the account that owns the Traffic Mirror session."""

    packet_length: Optional[int] = Field(default=UNSET, alias="PacketLength")
    """The number of bytes in each packet to mirror. These are the bytes after the VXLAN header. To mirror a subset, set
    this to the length (in bytes) to mirror. For example, if you set this value to 100, then the first 100 bytes that
    meet the filter criteria are copied to the target. Do not specify this parameter when you want to mirror the entire
    packet"""

    session_number: Optional[int] = Field(default=UNSET, alias="SessionNumber")
    """The session number determines the order in which sessions are evaluated when an interface is used by multiple
    sessions. The first session with a matching filter is the one that mirrors the packets. Valid values are 1-32766."""

    virtual_network_id: Optional[int] = Field(default=UNSET, alias="VirtualNetworkId")
    """The virtual network ID associated with the Traffic Mirror session."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror session."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Traffic Mirror session."""


class TrafficMirrorSessionDict(TypedDict):
    traffic_mirror_session_id: NotRequired[str]
    traffic_mirror_target_id: NotRequired[str]
    traffic_mirror_filter_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    owner_id: NotRequired[str]
    packet_length: NotRequired[int]
    session_number: NotRequired[int]
    virtual_network_id: NotRequired[int]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
