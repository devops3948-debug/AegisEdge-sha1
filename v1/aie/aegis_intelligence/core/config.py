from pydantic_settings import BaseSettings, SettingsConfigDict


class AIEConfig(BaseSettings):

    app_name: str = "Aegis Intelligence Engine"

    environment: str = "development"

    log_level: str = "INFO"

    schema_version: str = "1.0"

    max_payload_size: int = 65536

    max_future_timestamp_seconds: int = 300

    model_config = SettingsConfigDict(
        env_prefix="AIE_",
        env_file=".env",
        extra="ignore"
    )


settings = AIEConfig()
