# src/cautiousrobot/prune.py
from pathlib import Path
import pandas as pd

def _list_filenames(folder: Path) -> set[str]:
    if not folder.exists():
        return set()
    return {p.name for p in folder.rglob("*") if p.is_file()}

def prune_already_downloaded(source_df: pd.DataFrame, img_dir: Path) -> tuple[pd.DataFrame, pd.Series]:
    """
    Adds boolean column 'in_img_dir' to source_df and returns:
      - filtered copy that excludes rows whose filename already exists
      - the boolean Series for which rows were present
    Assumes source_df has a 'filename' column that matches the actual saved name.
    """
    present = _list_filenames(Path(img_dir))
    in_dir = source_df["filename"].astype(str).apply(lambda n: n in present)
    df = source_df.copy()
    df["in_img_dir"] = in_dir
    filtered = df.loc[~df["in_img_dir"]].reset_index(drop=True)
    return filtered, in_dir
