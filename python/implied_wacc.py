from dcf_model import load_inputs, dcf_value


def solve(f, low, high, target, tol=1e-10):
    """Finds x between low and high such that f(x) = target (bisection)."""
    f_low = f(low) - target
    f_high = f(high) - target
    if f_low * f_high > 0:
        raise ValueError("No solution between low and high")
    while high - low > tol:
        mid = (low + high) / 2
        f_mid = f(mid) - target
        if f_low * f_mid <= 0:
            high, f_high = mid, f_mid
        else:
            low, f_low = mid, f_mid
    return (low + high) / 2


x = load_inputs()
price = x["price"]


def value_at_wacc(w):
    return dcf_value(x["fcf"], w, x["g"], x["net_debt"], x["minorities"], x["shares"])


def value_at_g(g):
    return dcf_value(x["fcf"], x["wacc"], g, x["net_debt"], x["minorities"], x["shares"])


implied_wacc = solve(value_at_wacc, x["g"] + 0.005, 0.20, price)
implied_g = solve(value_at_g, -0.10, x["wacc"] - 0.005, price)

print(f"Our WACC:                        {x['wacc']:.2%}")
print(f"Our g:                           {x['g']:.2%}")
print(f"Model value per share:           {value_at_wacc(x['wacc']):.2f} EUR")
print(f"Market price:                    {price:.2f} EUR")
print()
print(f"Market-implied WACC (g = {x['g']:.0%}):   {implied_wacc:.2%}")
print(f"  check, value at that WACC:     {value_at_wacc(implied_wacc):.2f} EUR")
print(f"Market-implied g (WACC = {x['wacc']:.2%}): {implied_g:.2%}")
print(f"  check, value at that g:        {value_at_g(implied_g):.2f} EUR")