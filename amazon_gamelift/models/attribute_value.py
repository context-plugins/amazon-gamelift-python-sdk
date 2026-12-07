from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValue(SdkBaseModel):
    s: Optional[str] = Field(default=UNSET, alias="S")
    """For single string values. Maximum string length is 100 characters."""

    n: Optional[float] = Field(default=UNSET, alias="N")
    """For number values, expressed as double."""

    sl: Optional[list[str]] = Field(default=UNSET, alias="SL")
    """For a list of up to 100 strings. Maximum length for each string is 100 characters. Duplicate values are not
    recognized; all occurrences of the repeated value after the first of a repeated value are ignored."""

    sdm: Optional[dict[str, float]] = Field(default=UNSET, alias="SDM")
    """For a map of up to 10 data type:value pairs. Maximum length for each string value is 100 characters."""


class AttributeValueDict(TypedDict):
    s: NotRequired[str]
    n: NotRequired[float]
    sl: NotRequired[list[str]]
    sdm: NotRequired[dict[str, float]]
