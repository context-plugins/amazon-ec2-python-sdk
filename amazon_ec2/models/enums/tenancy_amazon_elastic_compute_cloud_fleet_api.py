from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyAmazonElasticComputeCloudFleetApi(str, Enum):
    """The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware. This
    parameter is not supported for CreateFleet. The host tenancy is not supported for ImportInstance or for T3 instances
    that are configured for the unlimited CPU credit option."""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


TenancyAmazonElasticComputeCloudFleetApiOrStr: TypeAlias = Annotated[
    TenancyAmazonElasticComputeCloudFleetApi | str, open_enum_validator(TenancyAmazonElasticComputeCloudFleetApi)
]
