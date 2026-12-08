from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceMetadataTagsAmazonElasticComputeCloudOperationsApi(str, Enum):
    """Indicates whether access to instance tags from the instance metadata is enabled or disabled. For more
    information, see View tags for your EC2 instances using instance metadata in the Amazon EC2 User Guide."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


InstanceMetadataTagsAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    InstanceMetadataTagsAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(InstanceMetadataTagsAmazonElasticComputeCloudOperationsApi),
]
