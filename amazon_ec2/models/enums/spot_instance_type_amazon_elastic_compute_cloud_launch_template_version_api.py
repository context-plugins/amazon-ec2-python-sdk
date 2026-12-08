from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """The Spot Instance request type."""

    ONE_TIME = "one-time"
    PERSISTENT = "persistent"

    __str__ = str.__str__


SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
