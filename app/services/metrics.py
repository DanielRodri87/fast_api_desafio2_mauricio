import numpy as np

def calculate_metrics(matriz: np.ndarray) -> tuple[float, float, float]:
    """
    Calcula a mediana, o valor mínimo e o valor máximo de uma matriz NumPy.

    Entradas
    ---------
    matriz : np.ndarray
        Array NumPy de qualquer forma (1D, 2D, ...). Os elementos são achatados
        (flatten) antes do cálculo para considerar todos os valores da matriz.

    Saídas
    ------
    tuple[float, float, float]
        Tupla contendo:
        - mediana (float): valor mediano dos elementos da matriz. Para um número par
          de elementos, retorna a média dos dois valores centrais.
        - mínimo (float): menor valor presente na matriz.
        - máximo (float): maior valor presente na matriz.

    Erros
    -----
    ValueError
        Se a matriz fornecida estiver vazia (tamanho zero), a operação de redução
        (min/max) ou o cálculo da mediana falharão e uma exceção será levantada.

    Observações
    ---------
    A mediana é calculada explicitamente ordenando os valores e selecionando o(s)
    elemento(s) central(is), em vez de usar funções prontas do NumPy.
    """

    flattened = matriz.flatten()
    sorted_values = np.sort(flattened)
    n = len(sorted_values)
    mid = n // 2
    
    if n % 2 == 0:
        median = (sorted_values[mid - 1] + sorted_values[mid]) / 2
    else:
        median = sorted_values[mid]

    min_value = matriz.min()
    max_value = matriz.max()
    
    return float(median), float(min_value), float(max_value)