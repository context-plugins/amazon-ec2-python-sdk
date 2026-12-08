from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_event_window_disassociation_request import (
    InstanceEventWindowDisassociationRequest,
    InstanceEventWindowDisassociationRequestDict,
)


class ActionDisassociateInstanceEventWindowRequest(SdkBaseModel):
    action: Literal["DisassociateInstanceEventWindow"] = Field(
        default="DisassociateInstanceEventWindow", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_event_window_id: str = Field(alias="InstanceEventWindowId")
    """The ID of the event window."""

    association_target: InstanceEventWindowDisassociationRequest = Field(alias="AssociationTarget")


class ActionDisassociateInstanceEventWindowRequestDict(TypedDict):
    action: Literal["DisassociateInstanceEventWindow"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_event_window_id: str
    association_target: InstanceEventWindowDisassociationRequestDict
