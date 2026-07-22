"""Financial frequency conventions."""
from enum import Enum
class Frequency(str, Enum):
    DAILY="D"; WEEKLY="W"; MONTHLY="M"; QUARTERLY="Q"; SEMIANNUAL="SA"; ANNUAL="A"
_PERIODS={Frequency.DAILY:252, Frequency.WEEKLY:52, Frequency.MONTHLY:12, Frequency.QUARTERLY:4, Frequency.SEMIANNUAL:2, Frequency.ANNUAL:1}
def periods_per_year(frequency: Frequency) -> int: return _PERIODS[Frequency(frequency)]
