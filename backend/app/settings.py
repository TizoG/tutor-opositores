from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Aplicacion Settings"""
    data_base_url: str
    secret_key: str
    allowed_origin: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
