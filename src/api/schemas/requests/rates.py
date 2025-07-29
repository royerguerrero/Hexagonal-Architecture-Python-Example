# FastAPI
from pydantic import BaseModel, Field, model_validator


class ListRatesRequest(BaseModel):
    start_year: int = Field(description="Start year (YYYY)", ge=1000, le=9999)
    start_month: int = Field(description="Start month (MM)", ge=1, le=12)
    end_year: int = Field(description="End year (YYYY)", ge=1000, le=9999)
    end_month: int = Field(description="End month (MM)", ge=1, le=12)

    @model_validator(mode="after")
    def validate(self):
        start_year = self.start_year
        start_month = self.start_month
        end_year = self.end_year
        end_month = self.end_month
        if (start_year, start_month) > (end_year, end_month):
            raise ValueError(
                f"Start date {start_year}/{start_month} cannot be after end date {end_year}/{end_month}.")

        return self
