from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceDiscoveryStatus(str, Enum):
    """The resource discovery status. active - Connection or permissions required to read the results of the resource
    discovery are intact. not-found - Connection or permissions required to read the results of the resource discovery
    are broken. This may happen if the owner of the resource discovery stopped sharing it or deleted the resource
    discovery. Verify the resource discovery still exists and the Amazon Web Services RAM resource share is still
    intact."""

    ACTIVE = "active"
    NOT_FOUND = "not-found"

    __str__ = str.__str__


ResourceDiscoveryStatusOrStr: TypeAlias = Annotated[
    ResourceDiscoveryStatus | str, open_enum_validator(ResourceDiscoveryStatus)
]
