import matplotlib
matplotlib.use('Agg') 
import matplotlib.pyplot as plt
import uuid
import os

from app.core.config import settings

def generate_bar_chart(min_val: float, median_val: float, max_val: float) -> str:
    """
    Gera o gráfico, salva em disco e retorna o nome do arquivo.

    Entrada:
    ---------
        min_val (float): Valor mínimo.
        median_val (float): Valor mediano.
        max_val (float): Valor máximo.
    Retorna:
    ---------
        str: Nome do arquivo do gráfico salvo.
    """

    names = ["Mínimo", "Mediana", "Máximo"]
    values = [min_val, median_val, max_val]

    plt.figure(figsize=(8, 6))
    plt.bar(names, values, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
    plt.ylabel("Valor")
    plt.title("Resumo: Mínimo / Mediana / Máximo")

    filename = f"plot_{uuid.uuid4().hex}.png"
    filepath = os.path.join(settings.IMAGES_DIR, filename)
    
    plt.savefig(filepath)
    plt.close()

    return filename