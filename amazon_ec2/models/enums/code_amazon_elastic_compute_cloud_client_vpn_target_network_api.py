from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudClientVpnTargetNetworkApi(str, Enum):
    """The state of the target network association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    ASSOCIATION_FAILED = "association-failed"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudClientVpnTargetNetworkApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudClientVpnTargetNetworkApi | str,
    open_enum_validator(CodeAmazonElasticComputeCloudClientVpnTargetNetworkApi),
]
