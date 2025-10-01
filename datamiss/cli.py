import sys
import argparse
import matplotlib.pyplot as plt

from .core import load_csv, create_plot, save_plot, show_plot

def parse_args():
    parser = argparse.ArgumentParser(description="Builds a missing data matrix plot")
    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="Path to the data file (.csv)"
    )  
    parser.add_argument(
        "-s", "--show", 
        action="store_true",
        help="Show the plot"
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        help="Save the plot to the specified file (e.g.: images/matrix.png)"
    )
    return parser.parse_args()

def run_datamiss():
    args = parse_args()

    df = load_csv(args.input)
    df.info()
    
    if args.output or args.show:
        create_plot(df)      

        if args.output:
            save_plot(args.output)
        if args.show:
            show_plot()  
def main() -> int:
    """Main entrypoint for CLI script."""
    try:
        run_datamiss()
        return 0
    
    except FileNotFoundError as e:
        print(f"[ERROR] File not found: {e}", file=sys.stderr)
        return 1
    
    except TypeError as e:
        print(f"[ERROR] Type error: {e}", file=sys.stderr)
        return 2
    
    except ValueError as e:
        print(f"[ERROR] Value error: {e}", file=sys.stderr)
        return 3        

    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}", file=sys.stderr)
        return 99

if __name__ == '__main__':
    sys.exit(main())