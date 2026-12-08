from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PurchaseRequest(SdkBaseModel):
    instance_count: int = Field(alias="InstanceCount")
    """The number of instances."""

    purchase_token: str = Field(alias="PurchaseToken")
    """The purchase token."""


class PurchaseRequestDict(TypedDict):
    instance_count: int
    purchase_token: str
