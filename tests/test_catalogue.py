import numpy as np, pandas as pd
from pathlib import Path
from quasars import physics as p
C = pd.read_csv(Path(__file__).resolve().parents[1] / "catalogue/catalogue.csv")


def test_provenance_complete():
    assert C[["source_id", "read_level", "mass_method"]].notna().all().all()


def test_ledd_column_matches_formula():
    assert np.allclose(C.l_edd_w, p.l_edd(C.mass_msun), rtol=1e-5)


def test_typed_rows_are_marked_memory():
    assert (C[C.source_id == "anchor_typed"].read_level == "memory").all() and C[C.source_id == "anchor_typed"].anchor.all()


def test_downloaded_rows_are_level_D():
    assert (C[C.source_id != "anchor_typed"].read_level == "D").all()
