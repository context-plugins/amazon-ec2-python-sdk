from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityLabel(str, Enum):
    """The severity of the finding. The valid values are the following Amazon Inspector severity levels, which
    correspond to CVSS score ranges: informational - CVSS score of 0. low - CVSS score of 0.1 to 3.9. medium - CVSS
    score of 4.0 to 6.9. high - CVSS score of 7.0 to 8.9. critical - CVSS score of 9.0 to 10.0. For more information,
    see Software package vulnerability severity in the Amazon Inspector User Guide."""

    INFORMATIONAL = "informational"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

    __str__ = str.__str__


SeverityLabelOrStr: TypeAlias = Annotated[SeverityLabel | str, open_enum_validator(SeverityLabel)]
