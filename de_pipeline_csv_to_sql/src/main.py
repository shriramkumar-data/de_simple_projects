from ingest import ingestion
from transform import transform
from load import save_parquet, save_to_db


if __name__=="__main__":
    raw_df = ingestion()
    processed_df = transform(raw_df)
    print(raw_df.shape)
    print(processed_df.shape)
    print(processed_df["customer_name"])
    save_parquet(processed_df)
    save_to_db(processed_df)