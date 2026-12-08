from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ena_srd_specification import EnaSrdSpecification, EnaSrdSpecificationDict


class ActionAttachNetworkInterfaceRequest(SdkBaseModel):
    action: Literal["AttachNetworkInterface"] = Field(default="AttachNetworkInterface", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card. Some instance types support multiple network cards. The primary network interface
    must be assigned to network card index 0. The default is network card index 0."""

    ena_srd_specification: Optional[EnaSrdSpecification] = Field(default=UNSET, alias="EnaSrdSpecification")
    ena_queue_count: Optional[int] = Field(default=UNSET, alias="EnaQueueCount")
    """The number of ENA queues to be created with the instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    device_index: int = Field(alias="DeviceIndex")
    """The index of the device for the network interface attachment."""


class ActionAttachNetworkInterfaceRequestDict(TypedDict):
    action: Literal["AttachNetworkInterface"]
    version: Literal["2016-11-15"]
    network_card_index: NotRequired[int]
    ena_srd_specification: NotRequired[EnaSrdSpecificationDict]
    ena_queue_count: NotRequired[int]
    dry_run: NotRequired[bool]
    network_interface_id: str
    instance_id: str
    device_index: int
