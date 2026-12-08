from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_architecture import SupportedArchitectureOrStr
from .enums.supported_feature import SupportedFeatureOrStr


class ProcessorInfo(SdkBaseModel):
    supported_architectures: Optional[list[SupportedArchitectureOrStr]] = Field(
        default=UNSET, alias="SupportedArchitectures"
    )
    """The architectures supported by the instance type."""

    sustained_clock_speed_in_ghz: Optional[float] = Field(default=UNSET, alias="SustainedClockSpeedInGhz")
    """The speed of the processor, in GHz."""

    supported_features: Optional[list[SupportedFeatureOrStr]] = Field(default=UNSET, alias="SupportedFeatures")
    """Indicates whether the instance type supports AMD SEV-SNP. If the request returns amd-sev-snp, AMD SEV-SNP is
    supported. Otherwise, it is not supported. For more information, see AMD SEV-SNP."""

    manufacturer: Optional[str] = Field(default=UNSET, alias="Manufacturer")
    """The manufacturer of the processor."""


class ProcessorInfoDict(TypedDict):
    supported_architectures: NotRequired[list[SupportedArchitectureOrStr]]
    sustained_clock_speed_in_ghz: NotRequired[float]
    supported_features: NotRequired[list[SupportedFeatureOrStr]]
    manufacturer: NotRequired[str]
