from src.rag.settings.settings import load_settings, Settings
from src.rag.index import Index

def main(settings: Settings):
    print(settings.model_dump())
    index = Index(settings)







if __name__ == "__main__":
    settings = load_settings()
    main(settings=settings)