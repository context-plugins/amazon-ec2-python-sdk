from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_instance_credit_specification_item_error import (
    UnsuccessfulInstanceCreditSpecificationItemError,
    UnsuccessfulInstanceCreditSpecificationItemErrorDict,
)


class UnsuccessfulInstanceCreditSpecificationItem(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    error: Optional[UnsuccessfulInstanceCreditSpecificationItemError] = Field(default=UNSET, alias="Error")


class UnsuccessfulInstanceCreditSpecificationItemDict(TypedDict):
    instance_id: NotRequired[str]
    error: NotRequired[UnsuccessfulInstanceCreditSpecificationItemErrorDict]
