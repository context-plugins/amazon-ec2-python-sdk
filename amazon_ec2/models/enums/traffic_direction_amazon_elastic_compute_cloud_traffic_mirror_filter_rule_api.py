from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApi(str, Enum):
    """The type of traffic."""

    INGRESS = "ingress"
    EGRESS = "egress"

    __str__ = str.__str__


TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr: TypeAlias = Annotated[
    TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApi | str,
    open_enum_validator(TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApi),
]
