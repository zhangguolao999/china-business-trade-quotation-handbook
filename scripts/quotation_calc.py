#!/usr/bin/env python3
"""
LightQuote Open-Source Quotation & Foreign Trade Calculator (Zero Dependencies)
中国商业报价与外贸单证零依赖开源算价脚本（Python 3.9+）

Covers:
  1. vat   - China VAT invoice markup & break-even pricing (with/without input VAT)
  2. area  - mm-to-sqm area pricing with minimum billable area threshold
  3. cbm   - Export CBM container estimation (20GP/40GP/40HQ) & volumetric weight (/5000, /6000)
  4. cif   - Incoterms FOB -> CIF (110% insurance rule) & export tax rebate net cost
  5. words - UCP 600 / L/C compliant English invoice amount in words (SAY TOTAL ... ONLY.)

Online free web calculators (no login required): https://qingbaojia.cn/tools
License: MIT
"""

from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import math
import sys

ONES = [
    "", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE",
    "TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN",
    "SEVENTEEN", "EIGHTEEN", "NINETEEN",
]
TENS = [
    "", "", "TWENTY", "THIRTY", "FORTY", "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"
]
SCALES = ["", "THOUSAND", "MILLION", "BILLION", "TRILLION"]

CURRENCY_NAMES = {
    "USD": ("US DOLLARS", "CENTS"),
    "EUR": ("EUROS", "CENTS"),
    "GBP": ("POUNDS STERLING", "PENCE"),
    "CNY": ("CHINESE YUAN", "CENTS"),
    "RMB": ("RENMINBI", "CENTS"),
    "HKD": ("HONG KONG DOLLARS", "CENTS"),
    "AUD": ("AUSTRALIAN DOLLARS", "CENTS"),
}


def q2(val: Decimal | float) -> Decimal:
    return Decimal(str(val)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _chunk_to_words(n: int) -> str:
    parts: list[str] = []
    if n >= 100:
        parts.append(f"{ONES[n // 100]} HUNDRED")
        n %= 100
    if n >= 20:
        t = TENS[n // 10]
        o = ONES[n % 10]
        parts.append(f"{t}-{o}" if o else t)
    elif n > 0:
        parts.append(ONES[n])
    return " ".join(parts)


def int_to_english_words(n: int) -> str:
    if n == 0:
        return "ZERO"
    parts: list[str] = []
    scale_idx = 0
    while n > 0:
        chunk = n % 1000
        if chunk:
            chunk_words = _chunk_to_words(chunk)
            scale = SCALES[scale_idx]
            parts.append(f"{chunk_words} {scale}".strip())
        n //= 1000
        scale_idx += 1
    return " ".join(reversed(parts))


def amount_to_say_total(amount: Decimal | str | float, currency: str = "USD") -> str:
    """Format invoice amount to UCP 600 / L/C standard SAY TOTAL wording."""
    val = q2(Decimal(str(amount)))
    if val < 0:
        raise ValueError("Amount must be non-negative")
    cur_code = currency.upper().strip()
    major_name, minor_name = CURRENCY_NAMES.get(cur_code, (cur_code, "CENTS"))

    whole = int(val)
    cents = int((val - Decimal(whole)) * 100)
    whole_words = int_to_english_words(whole)
    if cents == 0:
        return f"SAY TOTAL {major_name} {whole_words} ONLY."
    cents_words = int_to_english_words(cents)
    return f"SAY TOTAL {major_name} {whole_words} AND {minor_name} {cents_words} ONLY."


def calc_vat_breakeven(
    base_net_target: float,
    vat_rate: float = 0.13,
    surtax_rate: float = 0.12,
    input_vat_ratio: float = 0.0,
) -> dict:
    """
    Calculate minimum tax-inclusive quote to preserve net proceeds B when issuing VAT invoice.
    input_vat_ratio: fraction of output VAT offset by valid input VAT invoices (0.0 = no input VAT).
    """
    b = Decimal(str(base_net_target))
    r = Decimal(str(vat_rate))
    s = Decimal(str(surtax_rate))
    eff_factor = Decimal("1") - Decimal(str(input_vat_ratio))

    # P - (P/(1+r)*r*eff_factor)*(1+s) = B
    # P * (1 - (r * eff_factor * (1 + s)) / (1 + r)) = B
    denom = Decimal("1") - (r * eff_factor * (Decimal("1") + s)) / (Decimal("1") + r)
    p_min = q2(b / denom)
    output_vat = q2(p_min / (Decimal("1") + r) * r)
    payable_vat = q2(output_vat * eff_factor)
    surtax = q2(payable_vat * s)
    markup_pct = q2(((p_min - b) / b) * Decimal("100"))
    return {
        "base_target": str(q2(b)),
        "vat_rate_pct": f"{vat_rate * 100:.1f}%",
        "min_tax_inclusive_quote": str(p_min),
        "markup_pct": f"+{markup_pct}%",
        "output_vat": str(output_vat),
        "payable_vat": str(payable_vat),
        "surtax": str(surtax),
        "actual_net_received": str(q2(p_min - payable_vat - surtax)),
    }


def calc_area_pricing(
    length_mm: float,
    width_mm: float,
    qty: int = 1,
    min_area_sqm: float = 1.0,
    unit_price: float = 0.0,
) -> dict:
    actual_single = (Decimal(str(length_mm)) / Decimal("1000")) * (
        Decimal(str(width_mm)) / Decimal("1000")
    )
    billable_single = max(actual_single, Decimal(str(min_area_sqm)))
    total_billable = billable_single * Decimal(str(qty))
    total_price = q2(total_billable * Decimal(str(unit_price)))
    return {
        "actual_single_sqm": f"{actual_single:.4f}",
        "billable_single_sqm": f"{billable_single:.4f}",
        "qty": qty,
        "total_billable_sqm": f"{total_billable:.4f}",
        "total_price": str(total_price),
    }


def calc_cbm_and_volumetric(
    l_cm: float,
    w_cm: float,
    h_cm: float,
    cartons: int = 1,
    gross_kg_per_carton: float = 0.0,
) -> dict:
    single_cbm = (l_cm * w_cm * h_cm) / 1_000_000.0
    total_cbm = single_cbm * cartons
    total_gross = gross_kg_per_carton * cartons
    express_vol_kg = ((l_cm * w_cm * h_cm) / 5000.0) * cartons
    air_vol_kg = ((l_cm * w_cm * h_cm) / 6000.0) * cartons

    if total_cbm <= 13:
        container_rec = "LCL (拼箱更划算)"
    elif total_cbm <= 28:
        container_rec = "1 × 20GP (实装上限 26–28 CBM)"
    elif total_cbm <= 58:
        container_rec = "1 × 40GP (实装上限 56–58 CBM)"
    elif total_cbm <= 68:
        container_rec = "1 × 40HQ (实装上限 65–68 CBM)"
    else:
        n_hq = math.ceil(total_cbm / 67.0)
        container_rec = f"约 {n_hq} × 40HQ (按 67 CBM/柜估算)"

    return {
        "single_cbm": round(single_cbm, 4),
        "total_cbm": round(total_cbm, 4),
        "total_gross_kg": round(total_gross, 2),
        "express_volumetric_kg_div5000": round(express_vol_kg, 2),
        "express_chargeable_kg": round(max(total_gross, express_vol_kg), 2),
        "air_volumetric_kg_div6000": round(air_vol_kg, 2),
        "air_chargeable_kg": round(max(total_gross, air_vol_kg), 2),
        "container_recommendation": container_rec,
    }


def calc_cif_and_rebate(
    fob_usd: float,
    freight_usd: float,
    insurance_rate: float = 0.003,
    insurance_markup: float = 1.1,
) -> dict:
    cfr = Decimal(str(fob_usd)) + Decimal(str(freight_usd))
    denom = Decimal("1") - Decimal(str(insurance_markup)) * Decimal(str(insurance_rate))
    cif = q2(cfr / denom)
    insurance_fee = q2(cif - cfr)
    return {
        "fob_usd": str(q2(fob_usd)),
        "cfr_usd": str(q2(cfr)),
        "cif_usd": str(cif),
        "insurance_fee_usd": str(insurance_fee),
        "insured_value_110pct_usd": str(q2(cif * Decimal(str(insurance_markup)))),
    }


def run_self_tests() -> None:
    assert (
        amount_to_say_total("42500.00", "USD")
        == "SAY TOTAL US DOLLARS FORTY-TWO THOUSAND FIVE HUNDRED ONLY."
    )
    assert (
        amount_to_say_total("42500.75", "USD")
        == "SAY TOTAL US DOLLARS FORTY-TWO THOUSAND FIVE HUNDRED AND CENTS SEVENTY-FIVE ONLY."
    )
    vat = calc_vat_breakeven(100000, vat_rate=0.13, surtax_rate=0.12, input_vat_ratio=0.0)
    assert vat["min_tax_inclusive_quote"] == "114790.74", vat

    area = calc_area_pricing(800, 900, qty=5, min_area_sqm=1.0, unit_price=380)
    assert area["total_billable_sqm"] == "5.0000" and area["total_price"] == "1900.00", area

    cbm = calc_cbm_and_volumetric(50, 40, 35, cartons=10, gross_kg_per_carton=10.5)
    assert cbm["total_cbm"] == 0.7 and cbm["express_chargeable_kg"] == 140.0, cbm

    cif = calc_cif_and_rebate(42500, 1850, insurance_rate=0.003)
    assert Decimal(cif["cif_usd"]) > Decimal("44350"), cif
    print("ALL_SELF_TESTS_PASSED ✅")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="LightQuote Open-Source Quotation & Foreign Trade Calculator"
    )
    parser.add_argument("--test", action="store_true", help="Run built-in self tests")
    sub = parser.add_subparsers(dest="cmd")

    p_words = sub.add_parser("words", help="Convert amount to L/C SAY TOTAL English words")
    p_words.add_argument("amount", type=str)
    p_words.add_argument("--currency", default="USD")

    p_vat = sub.add_parser("vat", help="Calculate VAT invoice break-even quote")
    p_vat.add_argument("base", type=float)
    p_vat.add_argument("--rate", type=float, default=0.13)
    p_vat.add_argument("--surtax", type=float, default=0.12)
    p_vat.add_argument("--input-vat-ratio", type=float, default=0.0)

    p_area = sub.add_parser("area", help="Calculate mm-to-sqm area pricing with minimum area")
    p_area.add_argument("length_mm", type=float)
    p_area.add_argument("width_mm", type=float)
    p_area.add_argument("--qty", type=int, default=1)
    p_area.add_argument("--min-area", type=float, default=1.0)
    p_area.add_argument("--unit-price", type=float, default=0.0)

    p_cbm = sub.add_parser("cbm", help="Calculate CBM, container size & volumetric weight")
    p_cbm.add_argument("l_cm", type=float)
    p_cbm.add_argument("w_cm", type=float)
    p_cbm.add_argument("h_cm", type=float)
    p_cbm.add_argument("--cartons", type=int, default=1)
    p_cbm.add_argument("--gross-kg", type=float, default=0.0)

    p_cif = sub.add_parser("cif", help="Calculate CIF quote with 110% insurance rule")
    p_cif.add_argument("--fob", type=float, required=True)
    p_cif.add_argument("--freight", type=float, required=True)
    p_cif.add_argument("--ins-rate", type=float, default=0.003)

    args = parser.parse_args()
    if args.test:
        run_self_tests()
        return 0

    import json
    if args.cmd == "words":
        print(amount_to_say_total(args.amount, args.currency))
    elif args.cmd == "vat":
        print(json.dumps(calc_vat_breakeven(args.base, args.rate, args.surtax, args.input_vat_ratio), ensure_ascii=False, indent=2))
    elif args.cmd == "area":
        print(json.dumps(calc_area_pricing(args.length_mm, args.width_mm, args.qty, args.min_area, args.unit_price), ensure_ascii=False, indent=2))
    elif args.cmd == "cbm":
        print(json.dumps(calc_cbm_and_volumetric(args.l_cm, args.w_cm, args.h_cm, args.cartons, args.gross_kg), ensure_ascii=False, indent=2))
    elif args.cmd == "cif":
        print(json.dumps(calc_cif_and_rebate(args.fob, args.freight, args.ins_rate), ensure_ascii=False, indent=2))
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
