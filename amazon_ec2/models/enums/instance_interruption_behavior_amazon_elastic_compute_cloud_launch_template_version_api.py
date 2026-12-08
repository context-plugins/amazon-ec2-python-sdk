from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """The behavior when a Spot Instance is interrupted. The default is terminate."""

    HIBERNATE = "hibernate"
    STOP = "stop"
    TERMINATE = "terminate"

    __str__ = str.__str__


InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
