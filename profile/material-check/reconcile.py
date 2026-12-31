"""Reconcile a fictional canal segment with a cement ledger. Python 3.9+."""
from argparse import ArgumentParser
from dataclasses import dataclass
from decimal import Decimal as D
from typing import Optional


@dataclass(frozen=True)
class Ledger:
    opening_kg: int = 1200
    received_kg: int = 14000
    returned_kg: int = 500
    closing_kg: Optional[int] = 1780
    verified_outbound_kg: int = 0


@dataclass(frozen=True)
class Check:
    drawn_m3: D
    signed_m3: D
    expected_kg: D
    net_received_kg: int
    used_kg: Optional[int]
    variance_kg: Optional[D]
    state: str


def reconcile(ledger: Ledger, signed_m: D = D("20")) -> Check:
    """One crew, one period, uniform U-section. All the inputs are illustrative."""
    width, depth, thickness = D("3.00"), D("2.00"), D("0.30")
    length, cement_per_m3 = D("25"), D("325")
    if not signed_m.is_finite() or not 0 <= signed_m <= length:
        raise ValueError("Signed length is outside this example's drawing.")
    for quantity in vars(ledger).values():
        if quantity is not None and (type(quantity) is not int or quantity < 0):
            raise ValueError("Ledger quantities must be nonnegative whole kilograms.")
    area = width * depth - (width - 2 * thickness) * (depth - thickness)
    signed_volume = area * signed_m
    expected = signed_volume * cement_per_m3
    net = ledger.received_kg - ledger.returned_kg
    available = ledger.opening_kg + net - ledger.verified_outbound_kg
    if available < 0 or (ledger.closing_kg is not None and ledger.closing_kg > available):
        raise ValueError("Check receipts, returns, transfers and the count.")
    if ledger.closing_kg is None:
        return Check(area * length, signed_volume, expected, net, None, None, "COUNT_REQUIRED")
    used = available - ledger.closing_kg
    delta = used - expected
    return Check(area * length, signed_volume, expected, net, used, delta,
                 "MATCH" if delta == 0 else "REVIEW")


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("baseline", "missing-count", "transfer"),
                        default="baseline")
    args = parser.parse_args()
    samples = {
        "baseline": Ledger(),
        "missing-count": Ledger(closing_kg=None),
        "transfer": Ledger(verified_outbound_kg=440),
    }
    result = reconcile(samples[args.case])
    print(f"drawn={result.drawn_m3:.2f} m3   signed={result.signed_m3:.2f} m3")
    print(f"net received={result.net_received_kg} kg   expected={result.expected_kg:.0f} kg")
    if result.variance_kg is not None:
        print(f"used={result.used_kg} kg   variance={result.variance_kg:+.0f} kg")
    print(result.state)


if __name__ == "__main__":
    main()
