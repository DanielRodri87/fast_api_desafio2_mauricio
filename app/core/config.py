import os

class Settings:
    """Classe Settings que centraliza as configurações estáticas da aplicação.
    Esta classe define constantes e caminhos derivados usados pela API, como título
    do projeto, versão e diretórios para arquivos estáticos e imagens. Os caminhos
    são resolvidos em tempo de importação a partir da localização do módulo.
    Atributos:
        PROJECT_TITLE (str): Título do projeto exibido em documentação ou logs.
        VERSION (str): Versão atual da aplicação.
        BASE_DIR (str): Caminho absoluto para o diretório base do projeto (três níveis
            acima deste arquivo).
        STATIC_DIR (str): Caminho para o diretório estático dentro de BASE_DIR.
        IMAGES_DIR (str): Caminho para o subdiretório de imagens dentro de STATIC_DIR.
        IMAGES_URL_PATH (str): Prefixo de URL utilizado para servir imagens (ex.: "/static/images").
    Observações:
        - Os atributos BASE_DIR, STATIC_DIR e IMAGES_DIR são construídos dinamicamente
          com base no local do arquivo de configuração; portanto, dependem da estrutura
          de diretórios do projeto.
        - Valores aqui definidos são destinados a serem usados como constantes de
          configuração e não devem ser modificados em tempo de execução sem cuidado.
    """
    
    PROJECT_TITLE: str = "Matrix Evaluation API"
    VERSION: str = "1.0.0"
    
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    STATIC_DIR = os.path.join(BASE_DIR, "static")
    IMAGES_DIR = os.path.join(STATIC_DIR, "images")
    
    IMAGES_URL_PATH = "/static/images"

settings = Settings()

os.makedirs(settings.IMAGES_DIR, exist_ok=True)