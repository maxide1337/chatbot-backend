from pydantic_settings import BaseSettings, SettingsConfigDict # mit Pydantic_settings können Config Vars in der gesamten Anwedung bereit gestellt werden

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")  # Lädt Werte automatisch aus der .env-Datei

    DATABASE_URL: str = "sqlite:///./chat.db"                        # DATABASE_URL aus dem .env File mit Fallback default(sqlite)
    AWS_REGION: str = "us-east-1"                                    # AWS-Region, in der Bedrock aufgerufen wird
    BEDROCK_MODEL_ID: str = "anthropic.claude-3-haiku-20240307-v1:0" # ID des zu verwendenden Sprachmodells auf AWS Bedrock
    ALLOWED_ORIGINS: list[str]
    SECRET_KEY: str  # Geheimer Schlüssel zum Signieren der JWTs – im .env setzen, niemals hardcoden


settings = Settings()  # singleton für den import
