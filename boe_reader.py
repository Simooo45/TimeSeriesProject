# boe_utils.py
import pandas as pd

currencycodes = {
    "XUDLUSS": "US Dollar",
    "XUDLERS": "Euro",
    "XUDLCDS": "Canadian Dollar",
    "XUDLADS": "Australian Dollar",
    "XUDLNDS": "New Zealand Dollar",
    "XUDLNKS": "Norwegian Kroner",
    "XUDLSKS": "Swedish Krona",
    "XUDLDKS": "Danish Krone",
    "XUDLSFS": "Swiss Franc",
    "XUDLJYS": "Japanese Yen",
    "XUDLHDS": "Hong Kong Dollar",
    "XUDLSGS": "Singapore Dollar",
    "XUDLBK89": "Chinese Yuan (CNY)",
    "XUDLBK97": "Indian Rupee",
    "XUDLBK93": "South Korean Won",
    "XUDLTWS": "Taiwan Dollar",
    "XUDLBK83": "Malaysian Ringgit",
    "XUDLBK78": "Israeli Shekel",
    "XUDLBK25": "Czech Koruna",
    "XUDLBK33": "Hungarian Forint",
    "XUDLBK47": "Polish Zloty",
    "XUDLZOS4": "Romanian Leu (RON)",
    "XUDLZOS3": "Bulgarian Lev (BGN)",
    "XUDLSRS": "Saudi Riyal",
    "XUDLZRS": "South African Rand",
    "XUDLBK95": "Turkish Lira",
}


def find_date_col(df: pd.DataFrame) -> str:
    cands = [
        c for c in df.columns if c.lower() in ("date", "dates", "observation_date")
    ]
    if not cands:
        cands = [df.columns[0]]
    return cands[0]


def read_boe_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    dcol = find_date_col(df)
    df[dcol] = pd.to_datetime(df[dcol], errors="coerce")
    df = (
        df.dropna(subset=[dcol])
        .rename(columns={dcol: "Date"})
        .set_index("Date")
        .sort_index()
    )
    for c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def series_report(name: str, s: pd.Series):
    s_valid = s.dropna()
    start = s_valid.index.min()
    end = s_valid.index.max()
    missing = s.isna().sum()
    total = s.shape[0]
    if name in currencycodes:
        print(f"{name} is GBP per {currencycodes[name]}")
    print(
        f"[{name}] rows={total:,}  non-missing={total-missing:,}  missing={missing:,}"
    )
    if start is not None:
        print(f"  first valid: {start.date()}   last valid: {end.date()}")
