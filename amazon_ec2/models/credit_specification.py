from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreditSpecification(SdkBaseModel):
    cpu_credits: Optional[str] = Field(default=UNSET, alias="CpuCredits")
    """The credit option for CPU usage of a T instance. Valid values: standard | unlimited"""


class CreditSpecificationDict(TypedDict):
    cpu_credits: NotRequired[str]
