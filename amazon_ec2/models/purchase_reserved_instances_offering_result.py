from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PurchaseReservedInstancesOfferingResult(SdkBaseModel):
    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """The IDs of the purchased Reserved Instances. If your purchase crosses into a discounted pricing tier, the final
    Reserved Instances IDs might change. For more information, see Crossing pricing tiers in the Amazon EC2 User
    Guide."""


class PurchaseReservedInstancesOfferingResultDict(TypedDict):
    reserved_instances_id: NotRequired[str]
