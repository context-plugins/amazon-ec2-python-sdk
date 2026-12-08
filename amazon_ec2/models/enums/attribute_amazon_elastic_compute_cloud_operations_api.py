from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The attribute of the IP address."""

    DOMAIN_NAME = "domain-name"

    __str__ = str.__str__


AttributeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    AttributeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(AttributeAmazonElasticComputeCloudOperationsApi),
]
