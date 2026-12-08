from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """Indicates whether to enable the instance for AMD SEV-SNP. AMD SEV-SNP is supported with M6a, R6a, and C6a
    instance types only. For more information, see AMD SEV-SNP for Amazon EC2 instances."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(AmdSevSnpAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
