from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .successful_instance_credit_specification_item import (
    SuccessfulInstanceCreditSpecificationItem,
    SuccessfulInstanceCreditSpecificationItemDict,
)
from .unsuccessful_instance_credit_specification_item import (
    UnsuccessfulInstanceCreditSpecificationItem,
    UnsuccessfulInstanceCreditSpecificationItemDict,
)


class ModifyInstanceCreditSpecificationResult(SdkBaseModel):
    successful_instance_credit_specifications: Optional[list[SuccessfulInstanceCreditSpecificationItem]] = Field(
        default=UNSET, alias="SuccessfulInstanceCreditSpecifications"
    )
    """Information about the instances whose credit option for CPU usage was successfully modified."""

    unsuccessful_instance_credit_specifications: Optional[list[UnsuccessfulInstanceCreditSpecificationItem]] = Field(
        default=UNSET, alias="UnsuccessfulInstanceCreditSpecifications"
    )
    """Information about the instances whose credit option for CPU usage was not modified."""


class ModifyInstanceCreditSpecificationResultDict(TypedDict):
    successful_instance_credit_specifications: NotRequired[list[SuccessfulInstanceCreditSpecificationItemDict]]
    unsuccessful_instance_credit_specifications: NotRequired[list[UnsuccessfulInstanceCreditSpecificationItemDict]]
