def tem_to_daily_rate(tem):
    """Convert monthly effective rate (TEM) to daily rate"""
    return (1 + tem) ** (1/30) - 1


def create_events_list(payments, monthly_rates, rate_change_days):
    """Create sorted list of all events (payments and rate changes)"""
    events = []

    # Add rate changes
    for i, day in enumerate(rate_change_days):
        events.append({
            "day": day,
            "type": "rate_change",
            "value": monthly_rates[i]
        })

    # Add payments
    for payment in payments:
        events.append({
            "day": payment["day"],
            "type": "payment",
            "amount": payment["amount"]
        })

    # Sort by day
    events.sort(key=lambda x: x["day"])
    return events


def calculate_balance(target_day, initial_capital, monthly_rates, payments, rate_change_days):
    """
    Calculate credit balance state for any given day
    Returns: balance, capital, accumulated_interest, payment_history
    """

    # Create events list
    events = create_events_list(payments, monthly_rates, rate_change_days)

    # State variables
    current_balance = initial_capital
    current_capital = initial_capital
    accumulated_interest = 0
    current_rate = None
    current_daily_rate = None
    last_day = 1
    payment_history = []

    # Process events up to target_day
    for event in events:
        if event["day"] > target_day:
            break

        # Calculate growth from last_day to event["day"]
        if current_daily_rate is not None:
            days_elapsed = event["day"] - last_day
            if days_elapsed > 0:
                # Apply compound interest
                growth_factor = (1 + current_daily_rate) ** days_elapsed
                current_balance = current_balance * growth_factor

        # Process the event
        if event["type"] == "rate_change":
            # Update current rate
            current_rate = event["value"]
            current_daily_rate = tem_to_daily_rate(current_rate)

        elif event["type"] == "payment":
            payment_amount = event["amount"]

            # Calculate current accumulated interest
            interest_portion = current_balance - current_capital

            # Apply payment (interest first, then capital)
            if payment_amount >= interest_portion:
                # Payment covers all interest + some capital
                to_interest = interest_portion
                to_capital = payment_amount - interest_portion

                # Update balances
                accumulated_interest = 0
                current_capital -= to_capital
                current_balance = current_capital
            else:
                # Payment only covers part of interest
                to_interest = payment_amount
                to_capital = 0

                # Update balances
                accumulated_interest = interest_portion - payment_amount
                current_balance = current_capital + accumulated_interest

            # Record payment distribution
            payment_history.append({
                "day": event["day"],
                "payment": payment_amount,
                "to_interest": to_interest,
                "to_capital": to_capital,
                "remaining_capital": current_capital,
                "pending_interest": accumulated_interest
            })

        last_day = event["day"]

    # Handle case where target_day is after last processed event
    if target_day > last_day and current_daily_rate is not None:
        days_elapsed = target_day - last_day
        growth_factor = (1 + current_daily_rate) ** days_elapsed
        current_balance = current_balance * growth_factor
        accumulated_interest = current_balance - current_capital

    return {
        "day": target_day,
        "total_balance": current_balance,
        "capital_balance": current_capital,
        "accumulated_interest": current_balance - current_capital,
        "payment_history": payment_history
    }


# Example usage and test
if __name__ == "__main__":
    # Problem data
    initial_capital = 2_000_000
    monthly_rates = [0.2639, 0.2450, 0.2200]  # TEM for months 1, 2, 3
    rate_change_days = [1, 31, 61]
    payments = [
        {"day": 15, "amount": 200_000},
        {"day": 30, "amount": 150_000},
        {"day": 45, "amount": 300_000},
        {"day": 60, "amount": 250_000},
        {"day": 75, "amount": 180_000}
    ]


    # Test cases
    test_days = [15, 30, 37, 45, 60, 75, 90]

    for day in test_days:
        result = calculate_balance(
            day, initial_capital, monthly_rates, payments, rate_change_days)
        print(f"\n=== Day {day} ===")
        print(f"Total Balance: ${result['total_balance']:,.2f}")
        print(f"Capital Balance: ${result['capital_balance']:,.2f}")
        print(f"Accumulated Interest: ${result['accumulated_interest']:,.2f}")


        if result['payment_history']:
            print("Payment History:")
            for payment in result['payment_history']:
                print(f"  Day {payment['day']}: ${payment['payment']:,} "
                      f"(Interest: ${payment['to_interest']:,.2f}, "
                      f"Capital: ${payment['to_capital']:,.2f})")
