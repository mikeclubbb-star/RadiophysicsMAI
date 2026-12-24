import matplotlib.pyplot as plt


class Plotter:
    def show(self, frequencies, rcs_values, filename):
        # Только для графика переводим Гц в ГГц.
        frequencies_ghz = [f / 1e9 for f in frequencies]
        plt.figure(figsize=(9, 4.8))
        plt.plot(frequencies_ghz, rcs_values, color="#125785")
        plt.xlabel("Частота, ГГц")
        plt.ylabel("ЭПР, м²")
        plt.title("ЭПР идеально проводящей сферы")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(filename, dpi=220)
        plt.show()
