from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_unsuccessful_instance_credit_specification_item_error import (
    CodeUnsuccessfulInstanceCreditSpecificationItemErrorOrStr,
)


class UnsuccessfulInstanceCreditSpecificationItemError(SdkBaseModel):
    code: Optional[CodeUnsuccessfulInstanceCreditSpecificationItemErrorOrStr] = Field(default=UNSET, alias="Code")
    """The error code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The applicable error message."""


class UnsuccessfulInstanceCreditSpecificationItemErrorDict(TypedDict):
    code: NotRequired[CodeUnsuccessfulInstanceCreditSpecificationItemErrorOrStr]
    message: NotRequired[str]
