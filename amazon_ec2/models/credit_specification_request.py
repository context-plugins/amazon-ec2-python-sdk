from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreditSpecificationRequest(SdkBaseModel):
    cpu_credits: str = Field(alias="CpuCredits")
    """The credit option for CPU usage of a T instance. Valid values: standard | unlimited"""


class CreditSpecificationRequestDict(TypedDict):
    cpu_credits: str
