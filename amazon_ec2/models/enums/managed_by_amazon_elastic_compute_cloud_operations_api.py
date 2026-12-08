from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The entity that manages the account-level VPC Encryption Control configuration."""

    ACCOUNT = "account"
    DECLARATIVE_POLICY = "declarative-policy"

    __str__ = str.__str__


ManagedByAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    ManagedByAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(ManagedByAmazonElasticComputeCloudOperationsApi),
]
