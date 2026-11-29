"""Data models for the RSGB-to-Anytone conversion pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field
from pydantic import BaseModel, Field, ConfigDict


class RepeaterModel(BaseModel):
    """Pydantic model for raw repeater record validation from the RSGB API."""

    model_config = ConfigDict(populate_by_name=True)

    repeater: str = Field(default="")
    tx: int = Field(default=0)
    rx: int = Field(default=0)
    band: str = Field(default="")
    mode_codes: list[str] = Field(default_factory=list, alias="modeCodes")
    ctcss: float = Field(default=0.0)
    txbw: float = Field(default=12.5)
    town: str = Field(default="")
    status: str = Field(default="")
    type: str = Field(default="")
    locator: str = Field(default="")


@dataclass
class Repeater:
    """Raw repeater record from the RSGB API."""

    repeater: str  # callsign, e.g. "GB3CD-L"
    tx: int  # repeater TX frequency in Hz
    rx: int  # repeater RX frequency in Hz
    band: str  # e.g. "2M", "70CM"
    mode_codes: list[str] = field(default_factory=list)  # e.g. ["A", "M:3"]
    ctcss: float = 0.0
    txbw: float = 12.5
    town: str = ""
    status: str = ""
    type: str = ""
    locator: str = ""


@dataclass
class AnytoneChannel:
    """A single channel row for Anytone Channel.CSV."""

    name: str  # max 16 chars
    rx_freq: str  # MHz, 5 decimal places (radio receives = repeater TX)
    tx_freq: str  # MHz, 5 decimal places (radio transmits = repeater RX)
    channel_type: str  # "A-Analog" or "D-Digital"
    bandwidth: str = "12.5K"
    ctcss_encode: str = "Off"
    ctcss_decode: str = "Off"
    power: str = "High"
    color_code: int = 1
    slot: int = 1
    contact: str = ""
    contact_call_type: str = "Group Call"
    tx_prohibit: str = "Off"
    # Per-channel Anytone APRS switches.  Only analog channels use these; the
    # CSV stores the radio's own display strings.
    aprs_rx: str = "Off"
    aprs_report_type: str = "Off"
    analog_aprs_ptt_mode: str = "Off"
    # For zone assignment
    band: str = ""  # "2m" or "70cm"
    mode: str = ""  # "ANL" or "DMR"
    region: str = ""  # UK region, e.g. "NE", "SW", "LONDON"
    rpt_type: str = ""  # "RPT" or "GW"


@dataclass
class AnytoneZone:
    """A zone for Anytone Zone.CSV."""

    name: str  # max 16 chars
    channels: list[AnytoneChannel] = field(default_factory=list)


@dataclass
class TalkGroup:
    """A DMR talkgroup for TalkGroups.CSV."""

    name: str
    radio_id: int
    call_type: str = "Group Call"
    call_alert: str = "None"
