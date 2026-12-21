"""India School Fee Installment Planner (sample fees, estimate)."""
from dataclasses import dataclass
from datetime import date

@dataclass
class FeeComponent:
    name: str
    amount: float
    refundable: bool = False

COMPONENTS = [
    FeeComponent("Admission fee (one-time)", 25000),
    FeeComponent("Tuition fee", 96000),
    FeeComponent("Development fee", 12000),
    FeeComponent("Transport (bus)", 24000),
    FeeComponent("Books & uniform", 8000),
    FeeComponent("Exam & activity fee", 6000),
    FeeComponent("Caution deposit", 10000, refundable=True),
]

def total_fees(components=COMPONENTS, include_one_time=True):
    return sum(c.amount for c in components
               if include_one_time or "one-time" not in c.name)

def installment_schedule(amount, count, start=date(2026, 4, 10)):
    """Equal installments every 12/count months from April."""
    gap = 12 // count
    schedule = []
    base = round(amount / count)
    for i in range(count):
        month = start.month + i * gap
        year = start.year + (month - 1) // 12
        month = (month - 1) % 12 + 1
        pay = base if i < count - 1 else amount - base * (count - 1)
        schedule.append((date(year, month, start.day), pay))
    return schedule

def annual_discount(amount, rate=0.05, applicable_part=None):
    base = applicable_part if applicable_part is not None else amount
    return base * rate

def late_fee(installment, days_late, per_day=50, cap_rate=0.05):
    return min(days_late * per_day, installment * cap_rate)

def sibling_discount(tuition, siblings=1, rate=0.10):
    return tuition * rate * siblings

def monthly_saving_needed(amount, months):
    return amount / months

def main():
    print("=== India School Fee Installment Planner (sample fees) ===")
    print("Fee components:")
    for comp in COMPONENTS:
        tag = " (refundable)" if comp.refundable else ""
        print(f"  {comp.name:28s} Rs {comp.amount:>8,.0f}{tag}")
    first_year = total_fees()
    later_years = total_fees(include_one_time=False)
    print(f"\nFirst-year total : Rs {first_year:,.0f}")
    print(f"Later-year total : Rs {later_years:,.0f} (no admission fee)")
    for count, label in [(4, "Quarterly"), (3, "Triannual"), (12, "Monthly")]:
        schedule = installment_schedule(first_year, count)
        print(f"\n{label} installments ({count}):")
        for due, pay in schedule[:5]:
            print(f"  {due.isoformat()}  Rs {pay:,.0f}")
        if count > 5:
            print(f"  ... and {count - 5} more of Rs {schedule[-1][1]:,.0f}")
    tuition = next(c.amount for c in COMPONENTS if c.name == "Tuition fee")
    discount = annual_discount(first_year, applicable_part=tuition)
    print(f"\nAnnual upfront payment: 5% off tuition saves Rs {discount:,.0f}, "
          f"pay Rs {first_year - discount:,.0f}")
    quarterly = installment_schedule(first_year, 4)[0][1]
    for days in (5, 15, 30):
        print(f"  Late fee on Rs {quarterly:,.0f} installment, {days} days late: "
              f"Rs {late_fee(quarterly, days):,.0f}")
    print(f"Sibling discount (10% tuition, 1 sibling): Rs {sibling_discount(tuition):,.0f}/year")
    print(f"Save monthly for next year: Rs {monthly_saving_needed(later_years, 12):,.0f}/month")
    hike = 0.08
    print("\nProjected yearly fees at 8% annual hike:")
    amount = later_years
    for year in range(1, 6):
        print(f"  Year {year}: Rs {amount:,.0f}")
        amount *= (1 + hike)
    print("Note: sample fees; check your school fee circular.")

if __name__ == "__main__":
    main()

def transport_opt_out_saving():
    transport = next(c.amount for c in COMPONENTS if "Transport" in c.name)
    return transport

def extra_demo():
    print("\nExtra checks:")
    print(f"  Opting out of school bus saves Rs {transport_opt_out_saving():,.0f}/year")
    print(f"  Two children, later years, with sibling discount: "
          f"Rs {total_fees(include_one_time=False) * 2 - sibling_discount(96000):,.0f}/year")

if __name__ == "__main__":
    extra_demo()
