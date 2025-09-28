"""Day 28: Mergers & Acquisitions - Synergy Valuation & Accretion/Dilution Basics."""


def synergy_value(first_year_synergy, growth, discount_rate):
    """Growing-perpetuity value of after-tax synergies."""
    return first_year_synergy / (discount_rate - growth)


def acquisition_premium(offer_price, market_price, target_shares):
    """Total premium paid over the target's market value."""
    return (offer_price - market_price) * target_shares


def acquirer_npv(synergies_value, premium):
    """Value created (destroyed) for the acquiring shareholders."""
    return synergies_value - premium


def exchange_ratio(offer_price, acquirer_price):
    """Acquirer shares issued per target share."""
    return offer_price / acquirer_price


def pro_forma_eps(ni_acquirer, ni_target, pretax_synergies, tax_rate,
                  acquirer_shares, new_shares):
    """EPS of the combined company in an all-stock deal."""
    combined = ni_acquirer + ni_target + pretax_synergies * (1 - tax_rate)
    return combined / (acquirer_shares + new_shares)


def accretion_dilution(eps_standalone, eps_pro_forma):
    """Return the label and percentage change in EPS."""
    change = eps_pro_forma / eps_standalone - 1
    return ("accretive" if change > 0 else "dilutive"), change * 100


def breakeven_pretax_synergies(ni_acquirer, ni_target, tax_rate, acquirer_shares,
                               new_shares, eps_standalone):
    """Pre-tax synergies needed so that pro-forma EPS equals standalone EPS."""
    needed_income = eps_standalone * (acquirer_shares + new_shares)
    return (needed_income - ni_acquirer - ni_target) / (1 - tax_rate)


if __name__ == "__main__":
    market, offer, t_shares = 50.0, 58.0, 10.0          # money in millions
    v_syn = synergy_value(20.0, 0.02, 0.10)
    prem = acquisition_premium(offer, market, t_shares)
    print("Synergy value:", round(v_syn, 1), "| Premium:", prem, "| Acquirer NPV:", round(acquirer_npv(v_syn, prem), 1))
    a_ni, a_sh, a_px, t_ni = 300.0, 100.0, 40.0, 40.0
    new_sh = exchange_ratio(offer, a_px) * t_shares
    eps0 = a_ni / a_sh
    eps1 = pro_forma_eps(a_ni, t_ni, 25.0, 0.25, a_sh, new_sh)
    print("Exchange ratio:", exchange_ratio(offer, a_px), "| New shares:", new_sh)
    print("Standalone EPS:", round(eps0, 3), "| Pro forma:", round(eps1, 3), accretion_dilution(eps0, eps1))
    print("Break-even pre-tax synergies:", round(breakeven_pretax_synergies(a_ni, t_ni, 0.25, a_sh, new_sh, eps0), 2))
