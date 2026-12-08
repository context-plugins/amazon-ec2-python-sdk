from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_event_window_association_request import (
    InstanceEventWindowAssociationRequest,
    InstanceEventWindowAssociationRequestDict,
)


class ActionAssociateInstanceEventWindowRequest(SdkBaseModel):
    action: Literal["AssociateInstanceEventWindow"] = Field(default="AssociateInstanceEventWindow", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_event_window_id: str = Field(alias="InstanceEventWindowId")
    """The ID of the event window."""

    association_target: InstanceEventWindowAssociationRequest = Field(alias="AssociationTarget")


class ActionAssociateInstanceEventWindowRequestDict(TypedDict):
    action: Literal["AssociateInstanceEventWindow"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_event_window_id: str
    association_target: InstanceEventWindowAssociationRequestDict
