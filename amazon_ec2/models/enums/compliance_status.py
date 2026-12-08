from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceStatus(str, Enum):
    """The compliance status of the IPAM resource. For more information on compliance statuses, see Monitor CIDR usage
    by resource in the Amazon VPC IPAM User Guide."""

    COMPLIANT = "compliant"
    NONCOMPLIANT = "noncompliant"
    UNMANAGED = "unmanaged"
    IGNORED = "ignored"

    __str__ = str.__str__


ComplianceStatusOrStr: TypeAlias = Annotated[ComplianceStatus | str, open_enum_validator(ComplianceStatus)]
