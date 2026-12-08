from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.add_network_service import AddNetworkServiceOrStr
from .enums.remove_network_service import RemoveNetworkServiceOrStr


class ActionModifyTrafficMirrorFilterNetworkServicesRequest(SdkBaseModel):
    action: Literal["ModifyTrafficMirrorFilterNetworkServices"] = Field(
        default="ModifyTrafficMirrorFilterNetworkServices", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_filter_id: str = Field(alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""

    add_network_services: Optional[list[AddNetworkServiceOrStr]] = Field(default=UNSET, alias="AddNetworkServices")
    """The network service, for example Amazon DNS, that you want to mirror."""

    remove_network_services: Optional[list[RemoveNetworkServiceOrStr]] = Field(
        default=UNSET, alias="RemoveNetworkServices"
    )
    """The network service, for example Amazon DNS, that you no longer want to mirror."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyTrafficMirrorFilterNetworkServicesRequestDict(TypedDict):
    action: Literal["ModifyTrafficMirrorFilterNetworkServices"]
    version: Literal["2016-11-15"]
    traffic_mirror_filter_id: str
    add_network_services: NotRequired[list[AddNetworkServiceOrStr]]
    remove_network_services: NotRequired[list[RemoveNetworkServiceOrStr]]
    dry_run: NotRequired[bool]
