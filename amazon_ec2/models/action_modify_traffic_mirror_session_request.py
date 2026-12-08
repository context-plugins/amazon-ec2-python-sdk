from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remove_field_amazon_elastic_compute_cloud_traffic_mirror_session_api import (
    RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApiOrStr,
)


class ActionModifyTrafficMirrorSessionRequest(SdkBaseModel):
    action: Literal["ModifyTrafficMirrorSession"] = Field(default="ModifyTrafficMirrorSession", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_session_id: str = Field(alias="TrafficMirrorSessionId")
    """The ID of the Traffic Mirror session."""

    traffic_mirror_target_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorTargetId")
    """The Traffic Mirror target. The target must be in the same VPC as the source, or have a VPC peering connection
    with the source."""

    traffic_mirror_filter_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""

    packet_length: Optional[int] = Field(default=UNSET, alias="PacketLength")
    """The number of bytes in each packet to mirror. These are bytes after the VXLAN header. To mirror a subset, set
    this to the length (in bytes) to mirror. For example, if you set this value to 100, then the first 100 bytes that
    meet the filter criteria are copied to the target. Do not specify this parameter when you want to mirror the entire
    packet. For sessions with Network Load Balancer (NLB) traffic mirror targets, the default PacketLength will be set
    to 8500. Valid values are 1-8500. Setting a PacketLength greater than 8500 will result in an error response."""

    session_number: Optional[int] = Field(default=UNSET, alias="SessionNumber")
    """The session number determines the order in which sessions are evaluated when an interface is used by multiple
    sessions. The first session with a matching filter is the one that mirrors the packets. Valid values are 1-32766."""

    virtual_network_id: Optional[int] = Field(default=UNSET, alias="VirtualNetworkId")
    """The virtual network ID of the Traffic Mirror session."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description to assign to the Traffic Mirror session."""

    remove_fields: Optional[list[RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApiOrStr]] = Field(
        default=UNSET, alias="RemoveFields"
    )
    """The properties that you want to remove from the Traffic Mirror session. When you remove a property from a Traffic
    Mirror session, the property is set to the default."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyTrafficMirrorSessionRequestDict(TypedDict):
    action: Literal["ModifyTrafficMirrorSession"]
    version: Literal["2016-11-15"]
    traffic_mirror_session_id: str
    traffic_mirror_target_id: NotRequired[str]
    traffic_mirror_filter_id: NotRequired[str]
    packet_length: NotRequired[int]
    session_number: NotRequired[int]
    virtual_network_id: NotRequired[int]
    description: NotRequired[str]
    remove_fields: NotRequired[list[RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApiOrStr]]
    dry_run: NotRequired[bool]
