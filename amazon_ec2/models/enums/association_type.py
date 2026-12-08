from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationType(str, Enum):
    """The type of target that the application status check is associated with. Possible values: tag – The check applies
    to current and future instances with a matching tag key-value pair. instance-id – The check applies to a specific
    instance."""

    TAG = "tag"
    INSTANCE_ID = "instance-id"

    __str__ = str.__str__


AssociationTypeOrStr: TypeAlias = Annotated[AssociationType | str, open_enum_validator(AssociationType)]
