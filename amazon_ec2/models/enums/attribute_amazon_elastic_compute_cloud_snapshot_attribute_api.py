from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeAmazonElasticComputeCloudSnapshotAttributeApi(str, Enum):
    """The snapshot attribute you would like to view."""

    PRODUCT_CODES = "productCodes"
    CREATE_VOLUME_PERMISSION = "createVolumePermission"

    __str__ = str.__str__


AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr: TypeAlias = Annotated[
    AttributeAmazonElasticComputeCloudSnapshotAttributeApi | str,
    open_enum_validator(AttributeAmazonElasticComputeCloudSnapshotAttributeApi),
]
