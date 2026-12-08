from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamOrganizationalUnitExclusion(SdkBaseModel):
    organizations_entity_path: Optional[str] = Field(default=UNSET, alias="OrganizationsEntityPath")
    """An Amazon Web Services Organizations entity path. For more information on the entity path, see Understand the
    Amazon Web Services Organizations entity path in the Amazon Web Services Identity and Access Management User
    Guide."""


class IpamOrganizationalUnitExclusionDict(TypedDict):
    organizations_entity_path: NotRequired[str]
