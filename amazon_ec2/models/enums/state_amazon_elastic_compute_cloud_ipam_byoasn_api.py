from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudIpamByoasnApi(str, Enum):
    """The association's state."""

    DISASSOCIATED = "disassociated"
    FAILED_DISASSOCIATION = "failed-disassociation"
    FAILED_ASSOCIATION = "failed-association"
    PENDING_DISASSOCIATION = "pending-disassociation"
    PENDING_ASSOCIATION = "pending-association"
    ASSOCIATED = "associated"

    __str__ = str.__str__


StateAmazonElasticComputeCloudIpamByoasnApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudIpamByoasnApi | str, open_enum_validator(StateAmazonElasticComputeCloudIpamByoasnApi)
]
