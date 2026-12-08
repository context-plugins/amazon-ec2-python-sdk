from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionPurchaseCapacityBlockExtensionRequest(SdkBaseModel):
    action: Literal["PurchaseCapacityBlockExtension"] = Field(default="PurchaseCapacityBlockExtension", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_block_extension_offering_id: str = Field(alias="CapacityBlockExtensionOfferingId")
    """The ID of the Capacity Block extension offering to purchase."""

    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity reservation to be extended."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionPurchaseCapacityBlockExtensionRequestDict(TypedDict):
    action: Literal["PurchaseCapacityBlockExtension"]
    version: Literal["2016-11-15"]
    capacity_block_extension_offering_id: str
    capacity_reservation_id: str
    dry_run: NotRequired[bool]
