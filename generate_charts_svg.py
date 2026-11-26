"""
Pure-Python SVG Chart Generator for Benchmark Results.
Zero external library dependencies - produces crisp, vector SVG charts.
"""

import json
import os

def generate_svg_line_chart(title, x_labels, datasets, y_label="Time (ms)", width=720, height=420, output_file="chart.svg"):
    margin_left = 80
    margin_right = 160
    margin_top = 60
    margin_bottom = 60
    plot_w = width - margin_left - margin_right
    plot_h = height - margin_top - margin_bottom

    # Find max y value across datasets
    all_y = [v for ds in datasets for v in ds['data']]
    max_y = max(all_y) if all_y else 1.0
    if max_y <= 0:
        max_y = 1.0

    # Colors
    colors = {
        'Repeated Sorting': '#2563eb',
        'Min Heap': '#d97706',
        'Fenwick Tree': '#8b5cf6',
        'Order-Statistic Tree': '#10b981'
    }

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" style="background:#ffffff; font-family:-apple-system, sans-serif;">')
    
    # Title
    svg.append(f'<text x="{width/2}" y="32" font-size="17" font-weight="bold" fill="#0f172a" text-anchor="middle">{title}</text>')

    # Grid & Y ticks
    grid_count = 5
    for i in range(grid_count + 1):
        y_val = (max_y / grid_count) * i
        y_pos = margin_top + plot_h - (i / grid_count) * plot_h
        svg.append(f'<line x1="{margin_left}" y1="{y_pos}" x2="{margin_left + plot_w}" y2="{y_pos}" stroke="#e2e8f0" stroke-width="1" />')
        svg.append(f'<text x="{margin_left - 10}" y="{y_pos + 4}" font-size="11" fill="#64748b" text-anchor="end">{y_val:.2f}</text>')

    # Y-axis label
    svg.append(f'<text transform="rotate(-90)" x="{-margin_top - plot_h/2}" y="24" font-size="12" font-weight="600" fill="#475569" text-anchor="middle">{y_label}</text>')

    # X ticks
    n_points = len(x_labels)
    x_positions = []
    for i, label in enumerate(x_labels):
        x_pos = margin_left + (i / (n_points - 1)) * plot_w if n_points > 1 else margin_left + plot_w / 2
        x_positions.append(x_pos)
        svg.append(f'<line x1="{x_pos}" y1="{margin_top + plot_h}" x2="{x_pos}" y2="{margin_top + plot_h + 5}" stroke="#94a3b8" stroke-width="1" />')
        svg.append(f'<text x="{x_pos}" y="{margin_top + plot_h + 22}" font-size="11" fill="#64748b" text-anchor="middle">{label}</text>')

    svg.append(f'<text x="{margin_left + plot_w/2}" y="{height - 12}" font-size="12" font-weight="600" fill="#475569" text-anchor="middle">Dataset Size (Number of Elements)</text>')

    # Plot lines and points
    for ds in datasets:
        label = ds['label']
        color = colors.get(label, '#64748b')
        pts = []
        for i, val in enumerate(ds['data']):
            xp = x_positions[i]
            yp = margin_top + plot_h - (val / max_y) * plot_h
            pts.append((xp, yp))

        # Polyline
        points_str = " ".join([f"{x},{y}" for x, y in pts])
        svg.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.5" stroke-linejoin="round" points="{points_str}" />')

        # Circles
        for xp, yp in pts:
            svg.append(f'<circle cx="{xp}" cy="{yp}" r="4" fill="{color}" stroke="#ffffff" stroke-width="1.5" />')

    # Legend
    leg_x = margin_left + plot_w + 20
    leg_y = margin_top + 20
    for idx, ds in enumerate(datasets):
        label = ds['label']
        color = colors.get(label, '#64748b')
        cy = leg_y + idx * 26
        svg.append(f'<line x1="{leg_x}" y1="{cy}" x2="{leg_x + 18}" y2="{cy}" stroke="{color}" stroke-width="3" />')
        svg.append(f'<circle cx="{leg_x + 9}" cy="{cy}" r="3.5" fill="{color}" />')
        svg.append(f'<text x="{leg_x + 26}" y="{cy + 4}" font-size="11" font-weight="600" fill="#1e293b">{label}</text>')

    svg.append('</svg>')
    
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("\n".join(svg))
    print(f"Generated chart: {output_file}")


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    bench_file = os.path.join(root, 'benchmark_results.json')
    if not os.path.exists(bench_file):
        print("benchmark_results.json not found, running benchmark first...")
        from src.benchmark import BenchmarkSuite
        suite = BenchmarkSuite()
        data = suite.run_full_suite()
    else:
        with open(bench_file, 'r') as f:
            data = json.load(f)

    x_labels = [f"{d['dataset_size']:,}" for d in data]
    algos = list(data[0]['algorithms'].keys())

    # 1. k-th smallest chart
    kth_datasets = [{'label': a, 'data': [d['algorithms'][a]['kth_smallest_avg_ms'] for d in data]} for a in algos]
    generate_svg_line_chart(
        "k-th Smallest Query Runtime Comparison (Lower is Better)",
        x_labels,
        kth_datasets,
        y_label="Latency (ms)",
        output_file=os.path.join(root, 'assets', 'kth_query_latency.svg')
    )

    # 2. Rank query chart
    rank_datasets = [{'label': a, 'data': [d['algorithms'][a]['rank_query_avg_ms'] for d in data]} for a in algos]
    generate_svg_line_chart(
        "Rank Query Runtime Comparison (Lower is Better)",
        x_labels,
        rank_datasets,
        y_label="Latency (ms)",
        output_file=os.path.join(root, 'assets', 'rank_query_latency.svg')
    )

    # 3. Update query chart
    update_datasets = [{'label': a, 'data': [d['algorithms'][a]['update_avg_ms'] for d in data]} for a in algos]
    generate_svg_line_chart(
        "Score Update Runtime Comparison (Lower is Better)",
        x_labels,
        update_datasets,
        y_label="Latency (ms)",
        output_file=os.path.join(root, 'assets', 'update_latency.svg')
    )

if __name__ == "__main__":
    main()
