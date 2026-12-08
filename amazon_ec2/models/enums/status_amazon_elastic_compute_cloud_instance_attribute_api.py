from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudInstanceAttributeApi(str, Enum):
    """The attachment state."""

    ATTACHING = "attaching"
    ATTACHED = "attached"
    DETACHING = "detaching"
    DETACHED = "detached"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudInstanceAttributeApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudInstanceAttributeApi),
]
