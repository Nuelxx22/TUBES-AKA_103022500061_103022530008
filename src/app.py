import json
from pathlib import Path
import time

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from algorithms import BinarySearch, LinearSearch, PropertySearcher, merge_sort
from benchmark import SIZES, make_chart, run_benchmark
from data_loader import load_data, sample_data


ROOT = Path(__file__).resolve().parent.parent
CSV_FILE = ROOT / "data" / "house_prices.csv"
RESULT_JSON = ROOT / "screenshots" / "benchmark_results.json"


@st.cache_data
def get_houses():
    return load_data(CSV_FILE)


@st.cache_data
def get_subset(all_houses, n):
    subset = sample_data(all_houses, n, seed=42)
    start = time.perf_counter_ns()
    sorted_subset = merge_sort(subset)
    sort_ms = (time.perf_counter_ns() - start) / 1_000_000.0
    return subset, sorted_subset, round(sort_ms, 3)


def main():
    st.set_page_config(page_title="King County Property Finder", layout="wide")

    all_houses = get_houses()
    total_rows = len(all_houses)

    st.title("King County Property Finder")
    st.caption(
        "Pencarian Properti Berdasarkan ID — Strategy Pattern: Linear Search (Iteratif) vs Binary Search (Rekursif)"
    )

    st.sidebar.header("Pengaturan Pencarian")
    selected_n = st.sidebar.select_slider(
        "Ukuran Input Data (n)",
        options=[100, 200, 400, 600, 800, 1000, 5000, 10000, total_rows],
        value=1000,
    )
    selected_algo = st.sidebar.selectbox(
        "Mode Algoritma",
        ["Linear Search (Iteratif)", "Binary Search (Rekursif)"],
    )

    subset, sorted_subset, sort_ms = get_subset(all_houses, selected_n)

    st.sidebar.metric("Total Dataset", f"{total_rows:,} properti")
    st.sidebar.metric("Data Aktif (n)", f"{len(subset):,} properti")
    st.sidebar.metric("Waktu Merge Sort (n)", f"{sort_ms} ms")

    st.subheader("1. Pencarian Rumah Berdasarkan ID")

    id_first = subset[0]["id"]
    id_mid = sorted_subset[(len(sorted_subset) - 1) // 2]["id"]
    id_last = subset[-1]["id"]
    id_missing = 9999999999

    c1, c2, c3, c4 = st.columns(4)
    if c1.button(f"Best Linear ({id_first})"):
        st.session_state["input_id"] = str(id_first)
    if c2.button(f"Best Binary ({id_mid})"):
        st.session_state["input_id"] = str(id_mid)
    if c3.button(f"Akhir Linear ({id_last})"):
        st.session_state["input_id"] = str(id_last)
    if c4.button("Worst Case (9999999999)"):
        st.session_state["input_id"] = str(id_missing)

    default_id = st.session_state.get("input_id", str(id_first))
    id_text = st.text_input("Masukkan ID Properti", value=default_id)
    clicked = st.button("Cari Properti", type="primary")

    if clicked or "last_id" in st.session_state:
        if clicked:
            st.session_state["last_id"] = id_text.strip()

        query = st.session_state["last_id"]
        if not query.lstrip("-").isdigit():
            st.error("ID properti harus berupa angka bulat.")
        else:
            target_id = int(query)
            if selected_algo == "Binary Search (Rekursif)":
                searcher = PropertySearcher(BinarySearch())
                active_data = sorted_subset
            else:
                searcher = PropertySearcher(LinearSearch())
                active_data = subset

            result = searcher.search(active_data, target_id)
            time_us = round(result.time_ns / 1000.0, 3)

            if result.found:
                st.success(f"Properti dengan ID {target_id} ditemukan pada {len(active_data):,} data!")
            else:
                st.error(f"Properti dengan ID {target_id} tidak ditemukan pada {len(active_data):,} data.")

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Algoritma", result.algorithm)
            m2.metric("Jumlah Langkah", f"{result.steps} perbandingan")
            m3.metric("Waktu Eksekusi", f"{time_us} µs")
            m4.metric("Kompleksitas", result.complexity)

            if result.found and result.house:
                h = result.house
                detail_rows = [
                    {"Atribut": "ID Properti", "Nilai": str(h["id"])},
                    {"Atribut": "Harga", "Nilai": f"${h['price']:,.0f}"},
                    {"Atribut": "Tahun Dibangun (yr_built)", "Nilai": str(h["yr_built"])},
                    {"Atribut": "Kamar Mandi (bathrooms)", "Nilai": str(h["bathrooms"])},
                    {"Atribut": "Kamar Tidur (bedrooms)", "Nilai": str(h["bedrooms"])},
                    {"Atribut": "Luas Bangunan (sqft_living)", "Nilai": f"{h['sqft_living']:,} sqft"},
                    {"Atribut": "Jumlah Lantai (floors)", "Nilai": str(h["floors"])},
                    {"Atribut": "Kondisi & Grade", "Nilai": f"{h['condition']} (Grade {h['grade']})"},
                    {"Atribut": "Kode Pos (zipcode)", "Nilai": h["zipcode"]},
                ]
                st.table(pd.DataFrame(detail_rows))

    st.divider()
    st.subheader("2. Tabel Perbandingan Running Time")

    selected_sizes = st.multiselect(
        "Pilih ukuran data (n) untuk benchmark",
        options=[100, 200, 400, 600, 800, 1000, 2000, 5000],
        default=SIZES,
    )

    if st.button("Jalankan Ulang Benchmark"):
        if len(selected_sizes) == 0:
            st.warning("Pilih minimal 1 ukuran data.")
        else:
            with st.spinner("Mengukur waktu eksekusi..."):
                bench_data = run_benchmark(all_houses, selected_sizes)
                st.session_state["bench_data"] = bench_data
                RESULT_JSON.parent.mkdir(parents=True, exist_ok=True)
                with open(RESULT_JSON, "w", encoding="utf-8") as f:
                    json.dump(bench_data, f, indent=2)

    if "bench_data" in st.session_state:
        bench_data = st.session_state["bench_data"]
    elif RESULT_JSON.exists():
        bench_data = json.loads(RESULT_JSON.read_text(encoding="utf-8"))
    else:
        bench_data = run_benchmark(all_houses, SIZES)

    table_rows = []
    for r in bench_data["results"]:
        table_rows.append(
            {
                "Ukuran Data (n)": r["n"],
                "Merge Sort (ms)": r["sort_ms"],
                "Linear Best (µs)": r["linear_best_us"],
                "Linear Avg (µs)": r["linear_avg_us"],
                "Linear Worst (µs)": r["linear_worst_us"],
                "Binary Best (µs)": r["binary_best_us"],
                "Binary Avg (µs)": r["binary_avg_us"],
                "Binary Worst (µs)": r["binary_worst_us"],
                "Langkah Linear Worst": int(r["linear_worst_steps"]),
                "Langkah Binary Worst": int(r["binary_worst_steps"]),
            }
        )
    st.dataframe(pd.DataFrame(table_rows), width="stretch", hide_index=True)

    st.subheader("3. Grafik Perbandingan Running Time")
    fig = make_chart(bench_data)
    st.pyplot(fig)
    plt.close(fig)


if __name__ == "__main__":
    main()
