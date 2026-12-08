from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaximumSeverityLabel(str, Enum):
    """The maximum severity that an AMI's Amazon Inspector findings can have for the AMI to be allowed. Findings count
    whether or not a fix is available. For example, a value of medium allows AMIs whose highest severity is
    informational, low, or medium. The valid values are the following Amazon Inspector severity levels, which correspond
    to CVSS score ranges: informational - CVSS score of 0. low - CVSS score of 0.1 to 3.9. medium - CVSS score of 4.0 to
    6.9. high - CVSS score of 7.0 to 8.9. critical - CVSS score of 9.0 to 10.0. For more information, see Software
    package vulnerability severity in the A"""

    INFORMATIONAL = "informational"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

    __str__ = str.__str__


MaximumSeverityLabelOrStr: TypeAlias = Annotated[MaximumSeverityLabel | str, open_enum_validator(MaximumSeverityLabel)]
