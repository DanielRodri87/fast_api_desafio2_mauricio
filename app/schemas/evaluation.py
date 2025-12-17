from pydantic import BaseModel

class EvaluationResponse(BaseModel):
    """
    Representa a resposta de uma avaliação.

    Atributos:
        mean (float): Média dos valores avaliados (por exemplo, pontuação ou intensidade).
        max (float): Valor máximo observado na avaliação.
        min (float): Valor mínimo observado na avaliação.
        image_url (str): URL pública da imagem associada à avaliação.

    Observações:
        - Os valores numéricos são floats e devem refletir as unidades/escala do domínio da aplicação.
        - image_url deve ser uma URL válida acessível via HTTP/HTTPS.
        - Campos podem ser usados para exibir um resumo estatístico simples ou para processamento adicional.

    Exemplo:
            "mean": 0.75,
            "max": 1.0,
            "min": 0.2,
            "image_url": "https://example.com/image.jpg"
    """

    mean: float   
    max: float
    min: float
    image_url: str