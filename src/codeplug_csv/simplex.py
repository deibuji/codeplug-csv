"""Static simplex channel and zone builders."""

from __future__ import annotations

from .config import APRS_PTT_START, APRS_REPORT_ANALOG, APRS_RX_ON
from .models import AnytoneChannel, AnytoneZone


def _mhz_str(freq: float) -> str:
    """Format a frequency in MHz to 5 decimal places."""
    return f"{freq:.5f}"


def _name_freq(freq: float) -> str:
    """Format a frequency for a channel name with a fixed 4 decimal places.

    Four decimals are enough to represent the 12.5 kHz channel spacing exactly.
    The CSV Receive/Transmit columns remain at 5 decimal places.
    """
    return f"{freq:.4f}"


# ---------- Simplex channel plans ----------

# RSGB 2m FM/DV simplex channels are V16-V45 (145.200-145.5625 MHz).
# V46/V47 are low-power/adhoc repeater outputs, not simplex channels.
VHF_FM_SIMPLEX_CHANNELS: tuple[int, ...] = tuple(range(16, 46))

# RSGB 70cm FM/DV simplex channels are U272-U286 at 25 kHz spacing.
UHF_FM_SIMPLEX_CHANNELS: tuple[int, ...] = tuple(range(272, 287, 2))

# The same U channels are valid for DV simplex, so the DV zone carries copies
# alongside the dedicated DH1-DH8 DMR calling block.
UHF_DV_SIMPLEX_CHANNELS: tuple[int, ...] = UHF_FM_SIMPLEX_CHANNELS

# V16-V45 are usable for DV simplex, but these channels are designated for
# other purposes: internet gateways (V17-V19, V21, V23, V25, V27), slow Morse
# (V20), FM calling (V40), GB2RS news (V42), and rally/exhibition talk-in (V44).
VHF_DV_SIMPLEX_CHANNELS: tuple[int, ...] = (
    16,
    22,
    24,
    26,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    41,
    43,
    45,
)


def _dv_simplex_channel(name: str, freq: float) -> AnytoneChannel:
    """Build a UK-standard DMR simplex channel (CC1, TS1, TG9)."""
    return AnytoneChannel(
        name=name,
        rx_freq=_mhz_str(freq),
        tx_freq=_mhz_str(freq),
        channel_type="D-Digital",
        bandwidth="12.5K",
        color_code=1,
        slot=1,
        contact="Local",
    )


# ---------- Hotspot ----------


def hotspot_zone() -> AnytoneZone:
    """DMR hotspot channels on UK-allocated frequencies 434.000 and 438.800 MHz."""
    channels = [
        AnytoneChannel(
            name="HS 434 SMPLX",
            rx_freq=_mhz_str(434.000),
            tx_freq=_mhz_str(434.000),
            channel_type="D-Digital",
            bandwidth="12.5K",
            color_code=1,
            slot=1,
            contact="Local",
            power="Low",
        ),
        AnytoneChannel(
            name="HS 438 SMPLX",
            rx_freq=_mhz_str(438.800),
            tx_freq=_mhz_str(438.800),
            channel_type="D-Digital",
            bandwidth="12.5K",
            color_code=1,
            slot=1,
            contact="Local",
            power="Low",
        ),
        AnytoneChannel(
            name="HS RPT TS1",
            rx_freq=_mhz_str(434.000),
            tx_freq=_mhz_str(438.800),
            channel_type="D-Digital",
            bandwidth="12.5K",
            color_code=1,
            slot=1,
            contact="Local",
            power="Low",
        ),
        AnytoneChannel(
            name="HS RPT TS2",
            rx_freq=_mhz_str(434.000),
            tx_freq=_mhz_str(438.800),
            channel_type="D-Digital",
            bandwidth="12.5K",
            color_code=1,
            slot=2,
            contact="Local",
            power="Low",
        ),
    ]
    return AnytoneZone(name="HOTSPOT", channels=channels)


# ---------- UK Analog APRS ----------

# RSGB band plan: 144.800 MHz is the unconnected-net/MGM channel used by APRS
# (and UIView) across the UK and IARU Region 1.  It must be NBFM on 12.5 kHz
# spacing so it does not splatter into the 144.8125 MHz DV gateway.
UK_APRS_FREQ = 144.800


def aprs_zone() -> AnytoneZone:
    """The UK 2m analog APRS channel at 144.800 MHz.

    The channel enables analog APRS receive and configures the radio's APRS
    engine to send a position packet when PTT is pressed.  The APRS identity,
    path and beacon interval are global CPS settings, not channel columns.
    """
    freq_str = _mhz_str(UK_APRS_FREQ)
    channel = AnytoneChannel(
        name=f"APRS {_name_freq(UK_APRS_FREQ)}",
        rx_freq=freq_str,
        tx_freq=freq_str,
        channel_type="A-Analog",
        bandwidth="12.5K",
        aprs_rx=APRS_RX_ON,
        aprs_report_type=APRS_REPORT_ANALOG,
        analog_aprs_ptt_mode=APRS_PTT_START,
    )
    return AnytoneZone(name="APRS", channels=[channel])


# ---------- VHF FM Simplex ----------


def vhf_fm_simplex_zone() -> AnytoneZone:
    """V16-V45: 145.200-145.5625 MHz, 12.5K FM. V40 is the calling channel."""
    channels = []
    for i in VHF_FM_SIMPLEX_CHANNELS:
        freq = 145.200 + (i - 16) * 0.0125
        freq_str = _mhz_str(freq)
        name = f"V{i} {_name_freq(freq)} CL" if i == 40 else f"V{i} {_name_freq(freq)}"
        channels.append(
            AnytoneChannel(
                name=name,
                rx_freq=freq_str,
                tx_freq=freq_str,
                channel_type="A-Analog",
                bandwidth="12.5K",
            )
        )
    return AnytoneZone(name="VHF FM SMPLX", channels=channels)


# ---------- UHF FM Simplex ----------


def uhf_fm_simplex_zone() -> AnytoneZone:
    """U272-U286: 433.400-433.575 MHz, 12.5K FM. U280 is the calling channel."""
    channels = []
    for i in UHF_FM_SIMPLEX_CHANNELS:
        freq = 433.400 + (i - 272) * 0.0125
        freq_str = _mhz_str(freq)
        name = f"U{i} {_name_freq(freq)} CL" if i == 280 else f"U{i} {_name_freq(freq)}"
        channels.append(
            AnytoneChannel(
                name=name,
                rx_freq=freq_str,
                tx_freq=freq_str,
                channel_type="A-Analog",
                bandwidth="12.5K",
            )
        )
    return AnytoneZone(name="UHF FM SMPLX", channels=channels)


# ---------- VHF DV Simplex ----------


def vhf_dv_simplex_zone() -> AnytoneZone:
    """UK DV calling plus the usable 2m FM/DV simplex channels."""
    channels = [_dv_simplex_channel("DV 144.6125 CL", 144.6125)]
    for i in VHF_DV_SIMPLEX_CHANNELS:
        freq = 145.200 + (i - 16) * 0.0125
        channels.append(_dv_simplex_channel(f"V{i} DV {_name_freq(freq)}", freq))
    return AnytoneZone(name="VHF DV SMPLX", channels=channels)


# ---------- UHF DV Simplex ----------


def uhf_dv_simplex_zone() -> AnytoneZone:
    """DH1-DH8 plus U272-U286 DV simplex copies.

    DH1-DH8 use 438.5875-438.6750 MHz; DH3 is the dedicated DMR calling
    channel.  U272-U286 are the 70cm FM/DV simplex channels at 25 kHz spacing.
    """
    channels = []
    for i in range(1, 9):
        freq = 438.5875 + (i - 1) * 0.0125
        name = f"DH{i} {_name_freq(freq)}"
        if i == 3:
            name += " CL"
        channels.append(_dv_simplex_channel(name, freq))
    for i in UHF_DV_SIMPLEX_CHANNELS:
        freq = 433.400 + (i - 272) * 0.0125
        channels.append(_dv_simplex_channel(f"U{i} DV {_name_freq(freq)}", freq))
    return AnytoneZone(name="UHF DV SMPLX", channels=channels)


# ---------- PMR446 ----------


def pmr446_zone() -> AnytoneZone:
    """PMR 1-16: 446.00625-446.19375 MHz, 12.5K FM, TX prohibited."""
    channels = []
    for i in range(1, 17):
        freq = 446.00625 + (i - 1) * 0.0125
        freq_str = _mhz_str(freq)
        channels.append(
            AnytoneChannel(
                name=f"PMR {i}",
                rx_freq=freq_str,
                tx_freq=freq_str,
                channel_type="A-Analog",
                bandwidth="12.5K",
                tx_prohibit="On",
            )
        )
    return AnytoneZone(name="PMR446", channels=channels)


# ---------- ISS ----------


def iss_zone() -> AnytoneZone:
    """ISS channels: 5 doppler downlinks, cross-band repeater up/down."""
    doppler = [
        ("ISS RISE", 145.8050),
        ("ISS HIGH", 145.8025),
        ("ISS OVER", 145.8000),
        ("ISS LOW", 145.7975),
        ("ISS SET", 145.7950),
    ]
    uplink = _mhz_str(145.200)
    channels = []
    for name, dl_freq in doppler:
        channels.append(
            AnytoneChannel(
                name=name,
                rx_freq=_mhz_str(dl_freq),
                tx_freq=uplink,
                channel_type="A-Analog",
                bandwidth="25K",
            )
        )

    # Cross-band repeater uplink (145.990, CTCSS 67.0 encode)
    rpt_up_freq = _mhz_str(145.990)
    channels.append(
        AnytoneChannel(
            name="ISS RPT UP",
            rx_freq=rpt_up_freq,
            tx_freq=rpt_up_freq,
            channel_type="A-Analog",
            bandwidth="25K",
            ctcss_encode="67.0",
        )
    )

    # Cross-band repeater downlink (437.800)
    rpt_dn_freq = _mhz_str(437.800)
    channels.append(
        AnytoneChannel(
            name="ISS RPT DN",
            rx_freq=rpt_dn_freq,
            tx_freq=rpt_dn_freq,
            channel_type="A-Analog",
            bandwidth="25K",
        )
    )

    return AnytoneZone(name="ISS", channels=channels)


# ---------- Marine VHF ----------

# ITU Marine VHF simplex channels (ship TX = coast TX).
# Excludes Ch 70 (DSC), 75/76 (guard bands).
_MARINE_CHANNELS: list[tuple[int, float]] = [
    (6, 156.300),
    (8, 156.400),
    (9, 156.450),
    (10, 156.500),
    (11, 156.550),
    (12, 156.600),
    (13, 156.650),
    (14, 156.700),
    (15, 156.750),
    (16, 156.800),
    (17, 156.850),
    (27, 157.350),
    (67, 156.375),
    (68, 156.425),
    (69, 156.475),
    (71, 156.575),
    (72, 156.625),
    (73, 156.675),
    (74, 156.725),
    (77, 156.875),
    (87, 157.375),
    (88, 157.425),
]


def marine_vhf_zone() -> AnytoneZone:
    """22 simplex marine VHF channels, TX prohibited. Ch 16 is the calling channel."""
    channels = []
    for ch_num, freq in _MARINE_CHANNELS:
        freq_str = _mhz_str(freq)
        name = f"MAR {ch_num} CL" if ch_num == 16 else f"MAR {ch_num:02d}"
        channels.append(
            AnytoneChannel(
                name=name,
                rx_freq=freq_str,
                tx_freq=freq_str,
                channel_type="A-Analog",
                bandwidth="25K",
                tx_prohibit="On",
            )
        )
    return AnytoneZone(name="MARINE VHF", channels=channels)


# ---------- Public API ----------


def get_static_zones() -> list[AnytoneZone]:
    """Return all static simplex/utility zones."""
    return [
        hotspot_zone(),
        vhf_fm_simplex_zone(),
        uhf_fm_simplex_zone(),
        vhf_dv_simplex_zone(),
        uhf_dv_simplex_zone(),
        pmr446_zone(),
        iss_zone(),
        marine_vhf_zone(),
        aprs_zone(),
    ]
