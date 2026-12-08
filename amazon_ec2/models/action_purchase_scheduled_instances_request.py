from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .purchase_request import PurchaseRequest, PurchaseRequestDict


class ActionPurchaseScheduledInstancesRequest(SdkBaseModel):
    action: Literal["PurchaseScheduledInstances"] = Field(default="PurchaseScheduledInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see Ensuring
    Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    purchase_requests: list[PurchaseRequest] = Field(alias="PurchaseRequests")
    """The purchase requests."""


class ActionPurchaseScheduledInstancesRequestDict(TypedDict):
    action: Literal["PurchaseScheduledInstances"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    purchase_requests: list[PurchaseRequestDict]
