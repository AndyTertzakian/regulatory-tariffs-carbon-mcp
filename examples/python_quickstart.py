"""Quickstart: Query live SEC Exhibit 21, US Census HS10 Tariffs, Verra VCS, or Canadian 40-F via RapidAPI or Apify."""

import os
import httpx

RAPIDAPI_HOST = "sec-exhibit-21-subsidiaries-us-tariffs-verra-carbon-api.p.rapidapi.com"
RAPIDAPI_KEY = os.environ.get("RAPIDAPI_KEY", "")


def query_sec_exhibit_21(tickers: str = "AAPL,MSFT", jurisdiction: str = "Ireland") -> dict:
    resp = httpx.get(
        f"https://{RAPIDAPI_HOST}/v1/sec/exhibit-21/subsidiaries",
        params={"tickers": tickers, "jurisdiction_filter": jurisdiction, "max_items": 25},
        headers={"X-RapidAPI-Key": RAPIDAPI_KEY, "X-RapidAPI-Host": RAPIDAPI_HOST},
        timeout=30.0,
    )
    resp.raise_for_status()
    return resp.json()


def query_us_census_tariffs(hs_prefix: str = "8507", countries: str = "CN,JP,CA") -> dict:
    resp = httpx.get(
        f"https://{RAPIDAPI_HOST}/v1/census/tariffs",
        params={"flow": "imports", "hs_prefix": hs_prefix, "countries": countries, "min_value_usd": 50000, "max_items": 25},
        headers={"X-RapidAPI-Key": RAPIDAPI_KEY, "X-RapidAPI-Host": RAPIDAPI_HOST},
        timeout=30.0,
    )
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    if not RAPIDAPI_KEY:
        print("Set RAPIDAPI_KEY (free Basic tier on RapidAPI Hub) or inspect ./samples/*.csv locally.")
    else:
        print("SEC Exhibit 21 (Ireland):", query_sec_exhibit_21()["count"], "rows")
        print("US Census HS10 Tariffs:", query_us_census_tariffs()["count"], "rows")
