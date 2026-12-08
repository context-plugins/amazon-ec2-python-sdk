from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceMetadataTagsNopreference(str, Enum):
    """Enables or disables access to an instance's tags from the instance metadata. For more information, see View tags
    for your EC2 instances using instance metadata in the Amazon EC2 User Guide."""

    DISABLED = "disabled"
    ENABLED = "enabled"
    NO_PREFERENCE = "no-preference"

    __str__ = str.__str__


InstanceMetadataTagsNopreferenceOrStr: TypeAlias = Annotated[
    InstanceMetadataTagsNopreference | str, open_enum_validator(InstanceMetadataTagsNopreference)
]
