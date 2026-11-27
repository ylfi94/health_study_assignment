from .statistics import calculate_statistics
import matplotlib.pyplot as plt

class HealthAnalyzer:
    """Analyserar hälsodata."""

    def __init__(self, df):
        """
        Tar emot en Pandas DataFrame och sparar den
        som ett attribut i self.df.
        """
        self.df = df

    def calculate_statistics(self, column):
        """
        Beräknar medelvärde, median, antal observationer
        och standardavvikelse för en vald kolumn.
        """
        return calculate_statistics(self.df[column])

    def plot_histogram(self, column):
        """
        Skapar ett histogram som visar fördelningen
        av värdena i en vald kolumn.
        """
        plt.figure(figsize=(8, 5))
        plt.hist(self.df[column], bins=20, color="steelblue", edgecolor="black")
        plt.title(f"Fördelning av {column}")
        plt.xlabel(column)
        plt.ylabel("Antal deltagare")
        plt.show()

    def calculate_correlation(self, column1, column2):
        """
        Beräknar korrelationen mellan två valda kolumner.
        """
        return self.df[column1].corr(self.df[column2])

    def plot_scatter(self, x_column, y_column):
        """
        Skapar ett spridningsdiagram för två valda kolumner.
        """
        plt.figure(figsize=(8, 5))
        plt.scatter(self.df[x_column], self.df[y_column], alpha=0.5)
        plt.title(f"{y_column} i förhållande till {x_column}")
        plt.xlabel(x_column)
        plt.ylabel(y_column)
        plt.show()