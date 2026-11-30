"""Check conventions that can silently change the meaning of an experimental plot."""

import unittest

import matplotlib.pyplot as plt
import numpy as np
from diffraction_sorption import isotherm_trace, pxrd_trace


class InstrumentFigures(unittest.TestCase):
    def setUp(self):
        self.fig, self.ax = plt.subplots()

    def tearDown(self):
        plt.close(self.fig)

    def test_keep_branch_identity_and_acquisition_order(self):
        for branch, p, fill, line in [
            ("adsorption", [0.1, 0.4, 0.9], "#56669E", "-"),
            ("desorption", [0.9, 0.4, 0.1], "white", "-"),
            ("simulation", [0.1, 0.4, 0.9], "#56669E", "--"),
        ]:
            with self.subTest(branch=branch):
                artist = isotherm_trace(
                    self.ax,
                    p,
                    [0.1, 0.3, 0.6],
                    branch=branch,
                    label="A",
                    color="#56669E",
                    marker="o",
                )[0]
                np.testing.assert_array_equal(artist.get_xdata(), p)
                self.assertEqual(artist.get_markerfacecolor(), fill)
                self.assertEqual(artist.get_linestyle(), line)

    def test_offset_preserves_the_supplied_diffraction_intensity(self):
        intensity = np.array([5.0, 45.0, 15.0])
        pxrd_trace(
            self.ax,
            [5.0, 6.0, 7.0],
            intensity,
            offset=30,
            color="#56669E",
            label="Run 1",
        )
        np.testing.assert_array_equal(self.ax.lines[0].get_ydata(), [35.0, 75.0, 45.0])
        np.testing.assert_array_equal(intensity, [5.0, 45.0, 15.0])
        self.assertEqual(self.ax.texts[0].get_position(), (0.97, 30))
