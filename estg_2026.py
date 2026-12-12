"""Official § 32a EStG 2026 Tariff & 2026/2027 German Payroll Constants.

Interactive Web Calculator: https://gehaltklar.com/
"""
from __future__ import annotations

import math

PARAMS_2026 = {
    "grundfreibetrag": 12348,
    "soli_freigrenze_single": 20350,
    "mindestlohn": 13.90,
    "minijob_monthly": 603,
    "bbg_kv_pv": 69750,
    "bbg_rv_av": 101400,
    "kv_zusatz_avg_pct": 2.9,
}

ENACTED_2027 = {
    "mindestlohn": 14.60,
    "minijob_monthly": 633,
    "bbg_kv_pv": 76500,
    "bbg_rv_av": 106200,
    "jaeg": 84150,
    "kv_zusatz_avg_pct": 2.9,
}


def estg_2026_tariff(zve: float) -> int:
    """Official § 32a Abs. 1 EStG 2026 Grundtarif."""
    x = math.floor(max(0.0, zve))
    if x <= 12348:
        return 0
    if x <= 17799:
        y = (x - 12348) / 10000.0
        return math.floor((914.51 * y + 1400.0) * y)
    if x <= 69878:
        z = (x - 17799) / 10000.0
        return math.floor((173.10 * z + 2397.0) * z + 1034.87)
    if x <= 277825:
        return math.floor(0.42 * x - 11135.63)
    return math.floor(0.45 * x - 19470.38)


if __name__ == "__main__":
    print("EStG 2026 on 50,000 EUR zvE:", estg_2026_tariff(50000))
