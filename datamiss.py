import sys
import pandas as pd
import argparse
import missingno as msno
import matplotlib.pyplot as plt
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(description="Строит матричный график пропусков данных")
    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="Путь к файлу с данными (.csv)"
    )  
    parser.add_argument(
        "-s", "--show", 
        action="store_true",
        help="Показать график"
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        help="Сохранить график в указанный файл (например: images/matrix.png)"
    )
    return parser.parse_args()

def load_csv(path: str | Path) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File {p} not found.")
    return pd.read_csv(p)

def save_plot(df, output_path):
    """Сохраняет матрицу пропусков в файл"""
    # Создаем директорию если её нет
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Сохраняем график
    plt.figure(figsize=(12, 8))
    msno.matrix(df)
    plt.title("Матрица пропущенных данных")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"График сохранен в: {output_path}")


def run_datamiss():
    args = parse_args()

    df = load_csv(args.input)
    print("Dataset downloading")
    print("Info:")
    df.info()
    
    if args.output:
        save_plot(df, args.output)

    if args.show:
        msno.matrix(df)
        plt.show()    

def main():
    try:
        run_datamiss()
        return 0
    
    except FileNotFoundError as e:
        print(f"[ERROR] File not found: {e}", file=sys.stderr)
        return 1
    
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}", file=sys.stderr)
        return 99

if __name__ == '__main__':
    main()