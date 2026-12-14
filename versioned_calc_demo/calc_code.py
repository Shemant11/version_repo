"""
Calculation code under version control.

This file is what the versioning system tracks. The driver notebook hashes this file
before every run: if the LOGIC hash changes, CALC_VERSION must be bumped or the run fails.
Comments, docstrings and formatting changes do NOT change the logic hash.
"""

# ---------------------------------------------------------------------------
# CONFIG (changes here change results, so they count as version triggers)
# ---------------------------------------------------------------------------
TAX_RATE = 0.18            # applied on top of gross revenue
CORRECTION_FACTOR = 1.25   # flow-correction factor raised after meter recalibration

# ---------------------------------------------------------------------------
# CALCULATIONS
# ---------------------------------------------------------------------------
# IT IS THE CALCULATION SECTION
def gross_revenue(quantity, unit_price):
    """Gross revenue before correction and tax."""
    return quantity * unit_price

# this is the corrected calculation version
def corrected_revenue(quantity, unit_price):
    """Revenue after applying the flow correction factor."""
    return quantity * unit_price * CORRECTION_FACTOR


def net_revenue(quantity, unit_price):
    """Final net revenue: corrected, then taxed."""
    return corrected_revenue(quantity, unit_price) * (1 + TAX_RATE)
