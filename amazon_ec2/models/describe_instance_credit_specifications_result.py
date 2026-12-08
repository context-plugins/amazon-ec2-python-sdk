from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_credit_specification import InstanceCreditSpecification, InstanceCreditSpecificationDict


class DescribeInstanceCreditSpecificationsResult(SdkBaseModel):
    instance_credit_specifications: Optional[list[InstanceCreditSpecification]] = Field(
        default=UNSET, alias="InstanceCreditSpecifications"
    )
    """Information about the credit option for CPU usage of an instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInstanceCreditSpecificationsResultDict(TypedDict):
    instance_credit_specifications: NotRequired[list[InstanceCreditSpecificationDict]]
    next_token: NotRequired[str]
