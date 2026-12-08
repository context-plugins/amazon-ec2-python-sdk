from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulInstanceCreditSpecificationItem(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""


class SuccessfulInstanceCreditSpecificationItemDict(TypedDict):
    instance_id: NotRequired[str]
