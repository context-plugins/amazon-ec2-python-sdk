from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceMetadataTagsInstanceMetadataOptionsRequest(str, Enum):
    """Set to enabled to allow access to instance tags from the instance metadata. Set to disabled to turn off access to
    instance tags from the instance metadata. For more information, see View tags for your EC2 instances using instance
    metadata. Default: disabled"""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


InstanceMetadataTagsInstanceMetadataOptionsRequestOrStr: TypeAlias = Annotated[
    InstanceMetadataTagsInstanceMetadataOptionsRequest | str,
    open_enum_validator(InstanceMetadataTagsInstanceMetadataOptionsRequest),
]
