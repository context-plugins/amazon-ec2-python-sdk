from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveIpamOrganizationalUnitExclusion(SdkBaseModel):
    organizations_entity_path: Optional[str] = Field(default=UNSET, alias="OrganizationsEntityPath")
    """An Amazon Web Services Organizations entity path. Build the path for the OU(s) using Amazon Web Services
    Organizations IDs separated by a /. Include all child OUs by ending the path with /*. Example 1 Path to a child OU:
    o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-ghi0-awsccccc/ou-jkl0-awsddddd/ In this example, o-a1b2c3d4e5 is the
    organization ID, r-f6g7h8i9j0example is the root ID , ou-ghi0-awsccccc is an OU ID, and ou-jkl0-awsddddd is a child
    OU ID. IPAM will not manage the IP addresses in accounts in the child OU. Example 2 Path where all child OUs will be
    part of the exclusion: o-a1b2c3d4e5/r-f6g"""


class RemoveIpamOrganizationalUnitExclusionDict(TypedDict):
    organizations_entity_path: NotRequired[str]
