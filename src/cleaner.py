import pandas as pd


def clean_erp_data(input_path: str, output_path: str | None = None) -> pd.DataFrame:
    """
    ERP'den gelen ham veriyi temizler:
    - Boş stock_code alanlarını 'UNKNOWN' ile doldurur
    - Negatif quantity değerlerini 0 yapar
    - Tarihleri datetime'a çevirir, hatalıları doldurur
    """
    df = pd.read_csv(input_path)

    # Boş stok kodlarını doldur
    if "stock_code" in df.columns:
        df["stock_code"] = df["stock_code"].fillna("UNKNOWN")

    # Negatif stokları sıfırla
    if "quantity" in df.columns:
        df["quantity"] = df["quantity"].apply(lambda x: max(x, 0))

    # Tarih formatı düzeltme
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df["date"] = df["date"].fillna(method="ffill")

    if output_path is not None:
        df.to_csv(output_path, index=False)

    return df


if __name__ == "__main__":
    # Hızlı test için:
    cleaned = clean_erp_data("data/erp_stock_data.csv", "data/erp_stock_data_cleaned.csv")
    print(cleaned.head())
