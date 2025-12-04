from src.cleaner import clean_erp_data
from src.predictor import train_predictor


def main():
    input_path = "data/erp_stock_data.csv"

    print("[INFO] Veri temizleniyor...")
    df = clean_erp_data(input_path)

    print("[INFO] Model eğitiliyor...")
    model = train_predictor(df)

    print("[OK] Model eğitim tamamlandı ve 'models/demand_model.pkl' olarak kaydedildi.")


if __name__ == "__main__":
    main()
