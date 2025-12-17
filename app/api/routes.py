from fastapi import APIRouter, UploadFile, File, HTTPException

from app.schemas.evaluation import EvaluationResponse
from app.services import metrics, plotting, parser
from app.core.config import settings

router = APIRouter()

@router.post("/evaluation", response_model=EvaluationResponse)
async def evaluate_csv(file: UploadFile = File(...)):
    """
    Avalia um arquivo CSV enviado, calcula métricas e gera um gráfico.
    Descrição:
        Função assíncrona que recebe um arquivo CSV, faz o parse do conteúdo para uma
        matriz de valores, calcula métricas (mediana, mínimo e máximo), gera um gráfico
        de barras e retorna as métricas junto com a URL da imagem gerada.
    Parâmetros:
        file (UploadFile): Arquivo enviado via multipart/form-data. Deve ser um CSV.
                           Tipicamente fornecido por FastAPI como UploadFile com
                           dependência File(...).
    Retorno:
        dict: Dicionário com as chaves:
            - "mean" (float): valor da mediana calculada (atenção: a chave é "mean" mas
                              o valor corresponde à mediana).
            - "max" (float): valor máximo encontrado na matriz.
            - "min" (float): valor mínimo encontrado na matriz.
            - "image_url" (str): URL completa para o arquivo de imagem do gráfico gerado.
    Exceções:
        HTTPException(400): Se o arquivo não tiver extensão .csv ou se os dados forem
                            inválidos (lançado a partir de ValueError).
        HTTPException(500): Em caso de erro interno inesperado durante processamento.
    Efeitos colaterais:
        - Gera e salva uma imagem de gráfico (arquivo) e constrói a URL pública para acesso.
    """
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Arquivo deve ser CSV.")

    try:
        content = await file.read()
        
        # 1. Parse
        matriz = parser.parse_csv_to_matrix(content)
        
        # 2. Métricas
        median, min_val, max_val = metrics.calculate_metrics(matriz)
        
        # 3. Gráfico
        image_filename = plotting.generate_bar_chart(min_val, median, max_val)
        
        # Monta URL final
        full_image_url = f"{settings.IMAGES_URL_PATH}/{image_filename}"

        return {
            "mean": float(median),
            "max": float(max_val),
            "min": float(min_val),
            "image_url": str(full_image_url)
        }

    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")