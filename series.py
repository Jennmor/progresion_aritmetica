import pandas as pd

class ValidadorSeries:

    def __init__(self, numeros):
        """
        Inicializa la clase con una lista de números a evaluar.
        """
        self.numeros = numeros

    def validar_progresion(self):
        """
        Valida si la lista es una progresión aritmética
        y devuelve un mensaje explicando el resultado.
        """

        if not self.numeros or len(self.numeros) < 2:
            return "La serie no puede evaluarse porque tiene menos de 2 números."

        serie = pd.Series(self.numeros)

        # calcular diferencias
        diferencias = serie.diff().dropna()

        # verificar diferencias únicas
        if diferencias.nunique() == 1:
            diferencia = diferencias.iloc[0]
            return f"La serie {self.numeros} SÍ cumple una progresión aritmética porque la diferencia entre cada número es constante ({diferencia})."
        else:
            return f"La serie {self.numeros} NO cumple una progresión aritmética porque las diferencias entre números son {list(diferencias)} y no son constantes."