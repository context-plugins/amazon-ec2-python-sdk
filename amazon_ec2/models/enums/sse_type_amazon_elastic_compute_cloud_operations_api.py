from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SseTypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """This parameter is not returned by CreateVolume. Reserved for future use."""

    SSE_EBS = "sse-ebs"
    SSE_KMS = "sse-kms"
    NONE = "none"

    __str__ = str.__str__


SseTypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    SseTypeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(SseTypeAmazonElasticComputeCloudOperationsApi),
]
