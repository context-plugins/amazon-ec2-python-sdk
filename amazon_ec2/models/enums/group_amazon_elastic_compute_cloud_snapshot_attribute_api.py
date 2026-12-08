from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupAmazonElasticComputeCloudSnapshotAttributeApi(str, Enum):
    """The group to be added or removed. The possible value is all."""

    ALL = "all"

    __str__ = str.__str__


GroupAmazonElasticComputeCloudSnapshotAttributeApiOrStr: TypeAlias = Annotated[
    GroupAmazonElasticComputeCloudSnapshotAttributeApi | str,
    open_enum_validator(GroupAmazonElasticComputeCloudSnapshotAttributeApi),
]
