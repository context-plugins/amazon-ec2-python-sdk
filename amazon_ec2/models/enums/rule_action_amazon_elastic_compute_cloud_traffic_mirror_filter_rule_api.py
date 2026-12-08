from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApi(str, Enum):
    """The action to take on the filtered traffic."""

    ACCEPT = "accept"
    REJECT = "reject"

    __str__ = str.__str__


RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr: TypeAlias = Annotated[
    RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApi | str,
    open_enum_validator(RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApi),
]
