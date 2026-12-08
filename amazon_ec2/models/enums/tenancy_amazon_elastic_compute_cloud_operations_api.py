from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyAmazonElasticComputeCloudOperationsApi(str, Enum):
    """Indicates the tenancy of the Capacity Block extension offering. A Capacity Block can have one of the following
    tenancy settings: default - The Capacity Block is created on hardware that is shared with other Amazon Web Services
    accounts. dedicated - The Capacity Block is created on single-tenant hardware that is dedicated to a single Amazon
    Web Services account."""

    DEFAULT = "default"
    DEDICATED = "dedicated"

    __str__ = str.__str__


TenancyAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    TenancyAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(TenancyAmazonElasticComputeCloudOperationsApi),
]
