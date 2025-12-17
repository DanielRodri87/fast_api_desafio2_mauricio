from io import StringIO
import pandas as pd
import numpy as np

def parse_csv_to_matrix(csv_content: bytes) -> np.ndarray:
    """
    Converte bytes de um CSV em uma matriz NumPy.
    Assume que o CSV não tem cabeçalho.

    Entrada:
    ---------
        csv_content (bytes): Conteúdo do CSV em bytes.

    Retorna:
    ---------
        np.ndarray: Matriz NumPy com os dados do CSV.

    Raises:
    ---------
        ValueError: Se o CSV estiver vazio ou inválido.
    """
    s = str(csv_content, 'utf-8')
    data = StringIO(s)
    
    df = pd.read_csv(data, header=None)
    
    matriz = df.select_dtypes(include=[np.number]).to_numpy()
    
    if matriz.size == 0:
        raise ValueError("O CSV está vazio ou inválido.")
        
    return matriz