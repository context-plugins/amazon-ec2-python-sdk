from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.amd_sev_snp_amazon_elastic_compute_cloud_operations_api import (
    AmdSevSnpAmazonElasticComputeCloudOperationsApiOrStr,
)


class HostCpuOptionsRequest(SdkBaseModel):
    amd_sev_snp: Optional[AmdSevSnpAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="AmdSevSnp"
    )
    """Specifies whether AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) is enabled or disabled
    for the Dedicated Host. If you don't specify a value, AMD SEV-SNP is disabled."""


class HostCpuOptionsRequestDict(TypedDict):
    amd_sev_snp: NotRequired[AmdSevSnpAmazonElasticComputeCloudOperationsApiOrStr]
