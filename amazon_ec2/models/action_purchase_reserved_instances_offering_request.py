from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reserved_instance_limit_price import ReservedInstanceLimitPrice, ReservedInstanceLimitPriceDict


class ActionPurchaseReservedInstancesOfferingRequest(SdkBaseModel):
    action: Literal["PurchaseReservedInstancesOffering"] = Field(
        default="PurchaseReservedInstancesOffering", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_count: int = Field(alias="InstanceCount")
    """The number of Reserved Instances to purchase."""

    reserved_instances_offering_id: str = Field(alias="ReservedInstancesOfferingId")
    """The ID of the Reserved Instance offering to purchase."""

    purchase_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PurchaseTime")
    """The time at which to purchase the Reserved Instance, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    limit_price: Optional[ReservedInstanceLimitPrice] = Field(default=UNSET, alias="LimitPrice")


class ActionPurchaseReservedInstancesOfferingRequestDict(TypedDict):
    action: Literal["PurchaseReservedInstancesOffering"]
    version: Literal["2016-11-15"]
    instance_count: int
    reserved_instances_offering_id: str
    purchase_time: NotRequired[RFC3339DateTime]
    dry_run: NotRequired[bool]
    limit_price: NotRequired[ReservedInstanceLimitPriceDict]
