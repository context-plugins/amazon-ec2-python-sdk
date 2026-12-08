from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.amd_sev_snp_amazon_elastic_compute_cloud_launch_template_version_api import (
    AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .enums.nested_virtualization_cpu_options_request import NestedVirtualizationCpuOptionsRequestOrStr


class LaunchTemplateCpuOptionsRequest(SdkBaseModel):
    core_count: Optional[int] = Field(default=UNSET, alias="CoreCount")
    """The number of CPU cores for the instance."""

    threads_per_core: Optional[int] = Field(default=UNSET, alias="ThreadsPerCore")
    """The number of threads per CPU core. To disable multithreading for the instance, specify a value of 1. Otherwise,
    specify the default value of 2."""

    amd_sev_snp: Optional[AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="AmdSevSnp"
    )
    """Indicates whether to enable the instance for AMD SEV-SNP. AMD SEV-SNP is supported with M6a, R6a, and C6a
    instance types only. For more information, see AMD SEV-SNP for Amazon EC2 instances."""

    nested_virtualization: Optional[NestedVirtualizationCpuOptionsRequestOrStr] = Field(
        default=UNSET, alias="NestedVirtualization"
    )
    """Indicates whether to enable the instance for nested virtualization. Nested virtualization is supported only on
    8th generation Intel-based instance types (c8i, m8i, r8i, and their flex variants). When nested virtualization is
    enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance."""


class LaunchTemplateCpuOptionsRequestDict(TypedDict):
    core_count: NotRequired[int]
    threads_per_core: NotRequired[int]
    amd_sev_snp: NotRequired[AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    nested_virtualization: NotRequired[NestedVirtualizationCpuOptionsRequestOrStr]
