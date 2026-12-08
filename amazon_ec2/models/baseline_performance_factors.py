from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cpu_performance_factor import CpuPerformanceFactor, CpuPerformanceFactorDict


class BaselinePerformanceFactors(SdkBaseModel):
    cpu: Optional[CpuPerformanceFactor] = Field(default=UNSET, alias="Cpu")


class BaselinePerformanceFactorsDict(TypedDict):
    cpu: NotRequired[CpuPerformanceFactorDict]
