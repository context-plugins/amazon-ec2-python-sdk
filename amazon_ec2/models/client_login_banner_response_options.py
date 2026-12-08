from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientLoginBannerResponseOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Current state of text banner feature. Valid values: true | false"""

    banner_text: Optional[str] = Field(default=UNSET, alias="BannerText")
    """Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session
    is established. UTF-8 encoded characters only. Maximum of 1400 characters."""


class ClientLoginBannerResponseOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    banner_text: NotRequired[str]
