import re
import sys
import os

def parse_timestep_data(lines, start_idx):
    idx = start_idx
    nlines = len(lines)
    
    if idx >= nlines or not lines[idx].startswith("ITEM: TIMESTEP"):
        return None, None, None, None, nlines
    timestep = int(lines[idx+1].strip())
    idx += 2
    
    while idx < nlines and lines[idx].startswith("ITEM: BOX BOUNDS"):
        idx += 4
    
    if idx < nlines and lines[idx].startswith("ITEM: DIMENSION"):
        idx += 2
    
    if idx >= nlines or not lines[idx].startswith("ITEM: GRID SIZE"):
        return None, None, None, None, nlines
    idx += 1
    dims_line = lines[idx].strip()
    if not dims_line:
        idx += 1
        dims_line = lines[idx].strip()
    parts = dims_line.split()
    if len(parts) < 3:
        return None, None, None, None, nlines
    nx, ny, nz = map(int, parts[:3])
    idx += 1
    
    if idx >= nlines or not lines[idx].startswith("ITEM: GRID CELLS"):
        return None, None, None, None, nlines
    idx += 1
    
    num_cells = nx * ny * nz
    temperatures = []
    for i in range(num_cells):
        if idx + i >= nlines:
            break
        line = lines[idx + i].strip()
        if not line:
            continue
        cols = line.split()
        if len(cols) >= 5:
            try:
                t = float(cols[4])
                temperatures.append(t)
            except ValueError:
                pass
    
    idx += num_cells
    
    if not temperatures:
        return None, None, None, None, idx
    
    t_min = min(temperatures)
    t_max = max(temperatures)
    t_mean = sum(temperatures) / len(temperatures)
    return timestep, t_min, t_max, t_mean, idx

def analyze_dump_file(dump_filename):
    if not os.path.isfile(dump_filename):
        print(f"Error: File '{dump_filename}' not found.")
        sys.exit(1)
    
    with open(dump_filename, 'r') as f:
        lines = f.readlines()
    
    results = []
    idx = 0
    while idx < len(lines):
        ts, tmin, tmax, tmean, next_idx = parse_timestep_data(lines, idx)
        if ts is not None:
            results.append((ts, tmin, tmax, tmean))
        idx = next_idx
        while idx < len(lines) and lines[idx].strip() == '':
            idx += 1
    
    return results

def main():
    if len(sys.argv) > 1:
        dump_file = sys.argv[1]
    else:
        if os.path.exists("tmp.dump"):
            dump_file = "tmp.dump"
        elif os.path.exists("tmp_grid.txt"):
            dump_file = "tmp_grid.txt"
        else:
            print("Usage: python Te_analyze_dump.py <dump_file>")
            print("No default dump file (tmp.dump or tmp_grid.txt) found.")
            sys.exit(1)
    
    print(f"Analyzing dump file: {dump_file}")
    results = analyze_dump_file(dump_file)
    
    if not results:
        print("No valid timestep data found in file.")
        return
    
    print(f"Found {len(results)} timesteps with grid data.\n")
    print("=" * 70)
    print(f"{'Timestep':<12} | {'Min T (K)':<11} | {'Max T (K)':<11} | {'Mean T (K)':<11}")
    print("=" * 70)
    
    for ts, tmin, tmax, tmean in results:
        print(f"{ts:<12} | {tmin:<11.2f} | {tmax:<11.2f} | {tmean:<11.2f}")
    
    output_log = dump_file+".Te"
    with open(output_log, "w") as log:
        log.write("#Timestep Min_Temp Max_Temp Mean_Temp\n")
        for ts, tmin, tmax, tmean in results:
            log.write(f"{ts} {tmin:.6f} {tmax:.6f} {tmean:.6f}\n")
    
    print("=" * 70)
    print(f"Analysis complete. Metrics written to '{output_log}'")

if __name__ == "__main__":
    main()
