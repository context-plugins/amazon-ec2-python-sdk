from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.amd_sev_snp_launch_template_cpu_options import AmdSevSnpLaunchTemplateCpuOptionsOrStr
from .enums.nested_virtualization_launch_template_cpu_options import NestedVirtualizationLaunchTemplateCpuOptionsOrStr


class LaunchTemplateCpuOptions(SdkBaseModel):
    core_count: Optional[int] = Field(default=UNSET, alias="CoreCount")
    """The number of CPU cores for the instance."""

    threads_per_core: Optional[int] = Field(default=UNSET, alias="ThreadsPerCore")
    """The number of threads per CPU core."""

    amd_sev_snp: Optional[AmdSevSnpLaunchTemplateCpuOptionsOrStr] = Field(default=UNSET, alias="AmdSevSnp")
    """Indicates whether the instance is enabled for AMD SEV-SNP. For more information, see AMD SEV-SNP for Amazon EC2
    instances."""

    nested_virtualization: Optional[NestedVirtualizationLaunchTemplateCpuOptionsOrStr] = Field(
        default=UNSET, alias="NestedVirtualization"
    )
    """Indicates whether the instance is enabled for nested virtualization."""


class LaunchTemplateCpuOptionsDict(TypedDict):
    core_count: NotRequired[int]
    threads_per_core: NotRequired[int]
    amd_sev_snp: NotRequired[AmdSevSnpLaunchTemplateCpuOptionsOrStr]
    nested_virtualization: NotRequired[NestedVirtualizationLaunchTemplateCpuOptionsOrStr]
