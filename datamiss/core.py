import pandas as pd
import missingno as msno
import matplotlib.pyplot as plt
from pathlib import Path

def load_csv(path: str | Path) -> pd.DataFrame:
    """
    Load CSV file into pandas DataFrame.
    
    Parameters
    ----------
    path : str or Path
        Path to the CSV file to load.
        
    Returns
    -------
    pd.DataFrame
        Loaded data as pandas DataFrame.
        
    Raises
    ------
    FileNotFoundError
        If the specified file does not exist.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File {p} not found.")
    return pd.read_csv(p)

def create_plot(df: pd.DataFrame, 
                title: str = "Missing Data Matrix"
                ) -> None:
        
    """
    Create missing data matrix visualization using missingno.
    
    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing data to visualize missing patterns.
    title : str, optional
        Title for the plot. Default is "Missing Data Matrix".
        
    Raises
    ------
    TypeError
        If input is not a pandas DataFrame.
    ValueError
        If DataFrame is empty and cannot be visualized.
    """
        
    if not isinstance(df, pd.DataFrame):
        raise TypeError(f"Expected pandas DataFrame, got {type(df).__name__}") 

    if df.empty:
        raise ValueError("DataFrame is empty - nothing to visualize")

    msno.matrix(df)
    plt.title(title)

def ensure_dir(path: str | Path) -> Path:
    """
    Ensure directory exists, create if it doesn't.
    
    Parameters
    ----------
    path : str or Path
        Directory path to check and create if necessary.
        
    Returns
    -------
    Path
        Path object of the created or existing directory.
        
    Raises
    ------
    TypeError
        If path is not string or Path object.
    ValueError
        If path is empty or contains only whitespace.
    """
    if not isinstance(path, (str, Path)):
        raise TypeError(f"Path must be str or Path, got {type(path).__name__}")
    
    p = Path(path)
    
    if not str(p).strip():
        raise ValueError("Path cannot be empty or whitespace only")
    
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

def save_plot(out_path: str | Path) -> None:
    """
    Save current matplotlib figure to specified file path.
    
    Parameters
    ----------
    out_path : str or Path
        Output file path for saving the plot.
        
    Notes
    -----
    Automatically creates parent directories if they don't exist.
    """
    path = Path(out_path)
    
    ensure_dir(path.parent)
    plt.savefig(out_path, dpi=150)

def show_plot() -> None:
    """
    Display the current matplotlib figure.
    
    Notes
    -----
    Shows interactive plot window. Blocks execution until window is closed.
    """
    plt.show()