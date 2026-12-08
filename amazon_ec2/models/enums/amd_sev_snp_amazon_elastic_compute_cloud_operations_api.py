from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AmdSevSnpAmazonElasticComputeCloudOperationsApi(str, Enum):
    """Specifies whether AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) is enabled or disabled
    for the Dedicated Host. If you don't specify a value, AMD SEV-SNP is disabled."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AmdSevSnpAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    AmdSevSnpAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(AmdSevSnpAmazonElasticComputeCloudOperationsApi),
]
