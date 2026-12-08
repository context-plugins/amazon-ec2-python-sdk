from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware."""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


TenancyAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    TenancyAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(TenancyAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
