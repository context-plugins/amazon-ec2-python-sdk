from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_fleet_error_item import DeleteFleetErrorItem, DeleteFleetErrorItemDict
from .delete_fleet_success_item import DeleteFleetSuccessItem, DeleteFleetSuccessItemDict


class DeleteFleetsResult(SdkBaseModel):
    successful_fleet_deletions: Optional[list[DeleteFleetSuccessItem]] = Field(
        default=UNSET, alias="SuccessfulFleetDeletions"
    )
    """Information about the EC2 Fleets that are successfully deleted."""

    unsuccessful_fleet_deletions: Optional[list[DeleteFleetErrorItem]] = Field(
        default=UNSET, alias="UnsuccessfulFleetDeletions"
    )
    """Information about the EC2 Fleets that are not successfully deleted."""


class DeleteFleetsResultDict(TypedDict):
    successful_fleet_deletions: NotRequired[list[DeleteFleetSuccessItemDict]]
    unsuccessful_fleet_deletions: NotRequired[list[DeleteFleetErrorItemDict]]
