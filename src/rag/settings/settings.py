from pydantic import BaseModel
import yaml

class IndexSettings(BaseModel):
    input: str

class Settings(BaseModel):
    index: IndexSettings

def load_settings():
    with open("src/rag/settings/settings.yaml") as f:
        cfg = yaml.load(f, Loader=yaml.FullLoader)
    
    settings = Settings(**cfg)
    return settings