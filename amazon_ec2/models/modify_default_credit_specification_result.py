from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_family_credit_specification import (
    InstanceFamilyCreditSpecification,
    InstanceFamilyCreditSpecificationDict,
)


class ModifyDefaultCreditSpecificationResult(SdkBaseModel):
    instance_family_credit_specification: Optional[InstanceFamilyCreditSpecification] = Field(
        default=UNSET, alias="InstanceFamilyCreditSpecification"
    )


class ModifyDefaultCreditSpecificationResultDict(TypedDict):
    instance_family_credit_specification: NotRequired[InstanceFamilyCreditSpecificationDict]
