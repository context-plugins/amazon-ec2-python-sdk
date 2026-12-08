from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyTypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The required public endorsement key type."""

    RSA_2048 = "rsa-2048"
    ECC_SEC_P384 = "ecc-sec-p384"

    __str__ = str.__str__


KeyTypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    KeyTypeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(KeyTypeAmazonElasticComputeCloudOperationsApi),
]
