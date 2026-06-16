
"""
Unit test for energy monitor.
"""

import unittest

from energy_monitor import (
    calculate_energy_financials
)


class TestEnergyFinancials(
    unittest.TestCase
):
    """
    Test energy calculations.
    """

    def test_below_discount():
        """
        Total consumption
        below 50000 kWh.
        """
        devices = [
            {
                "old_index": 0,
                "new_index": 40000
            }
        ]

        result = (
            calculate_energy_financials(
                devices
            )
        )

        self.assertEqual(
            result,
            (
                40000,
                0,
                120000000
            )
        )

    def test_exact_discount():
        """
        Exactly 50000 kWh.
        """
        devices = [
            {
                "old_index": 0,
                "new_index": 50000
            }
        ]

        result = (
            calculate_energy_financials(
                devices
            )
        )

        self.assertEqual(
            result,
            (
                50000,
                3,
                145500000
            )
        )

    def test_above_discount():
        """
        Above 50000 kWh.
        """
        devices = [
            {
                "old_index": 0,
                "new_index": 60000
            }
        ]

        result = (
            calculate_energy_financials(
                devices
            )
        )

        self.assertEqual(
            result,
            (
                60000,
                3,
                174600000
            )
        )


if __name__ == "__main__":
    unittest.main()

