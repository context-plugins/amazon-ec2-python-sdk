from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.amd_sev_snp import AmdSevSnpOrStr
from .enums.nested_virtualization import NestedVirtualizationOrStr


class CpuOptions(SdkBaseModel):
    core_count: Optional[int] = Field(default=UNSET, alias="CoreCount")
    """The number of CPU cores for the instance."""

    threads_per_core: Optional[int] = Field(default=UNSET, alias="ThreadsPerCore")
    """The number of threads per CPU core."""

    amd_sev_snp: Optional[AmdSevSnpOrStr] = Field(default=UNSET, alias="AmdSevSnp")
    """Indicates whether the instance is enabled for AMD SEV-SNP. For more information, see AMD SEV-SNP."""

    nested_virtualization: Optional[NestedVirtualizationOrStr] = Field(default=UNSET, alias="NestedVirtualization")
    """Indicates whether the instance is enabled for nested virtualization."""


class CpuOptionsDict(TypedDict):
    core_count: NotRequired[int]
    threads_per_core: NotRequired[int]
    amd_sev_snp: NotRequired[AmdSevSnpOrStr]
    nested_virtualization: NotRequired[NestedVirtualizationOrStr]
