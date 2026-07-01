import os
import sys

def analyze_chunk_file(file_path, output_file):
    if not os.path.exists(file_path):
        print(f"File '{file_path}' not found.")
        return False

    file_name = os.path.basename(file_path)
    print(f"\nProcessing file: {file_name}")
    print("=" * 80)
    print(f"{'Timestep':<12} | {'Min T (K)':<11} | {'Max T (K)':<11} | {'Mean T (K)':<11}")
    print("=" * 80)

    with open(file_path, 'r') as f:
        lines = f.readlines()

    line_idx = 0
    total_lines = len(lines)
    
    summary_data = []
    block_counter = 1

    while line_idx < total_lines:
        line = lines[line_idx].strip()

        if not line or line.startswith('#'):
            line_idx += 1
            continue

        parts = line.split()
        
        if len(parts) == 2:
            try:
                timestep = int(parts[0])
                num_chunks = int(parts[1])
                
                temperatures = []
                line_idx += 1
                chunks_read = 0

                while chunks_read < num_chunks and line_idx < total_lines:
                    data_line = lines[line_idx].strip()
                    
                    if not data_line or data_line.startswith('#'):
                        line_idx += 1
                        continue

                    data_parts = data_line.split()
                    if len(data_parts) >= 2:
                        try:
                            temp_val = float(data_parts[1])
                            temperatures.append(temp_val)
                            chunks_read += 1
                        except ValueError:
                            pass
                    
                    line_idx += 1

                if temperatures:
                    min_temp = min(temperatures)
                    max_temp = max(temperatures)
                    mean_temp = sum(temperatures) / len(temperatures)
                    
                    print(f"{timestep:<12} | {min_temp:<11.2f} | {max_temp:<11.2f} | {mean_temp:<11.2f}")
                    
                    summary_data.append(f"{timestep} {min_temp:.6f} {max_temp:.6f} {mean_temp:.6f}\n")
                    block_counter += 1
                else:
                    print(f"Warning: Timestep {timestep} contained no valid numeric values.")
                
                continue

            except ValueError:
                line_idx += 1
                continue
        else:
            line_idx += 1

    if summary_data:
        with open(output_file, 'w') as out_f:
            out_f.write("#Timestep Min_Temp Max_Temp Mean_Temp\n")
            out_f.writelines(summary_data)
        print("=" * 80)
        print(f"Metrics written to '{output_file}'")
        return True
    else:
        print(f"\n No valid snapshot datasets discovered in '{file_path}'.")
        return False

if __name__ == "__main__":
    # Mandatory single argument: input file
    if len(sys.argv) != 2:
        print("Usage: python Ta.py <input_file>")
        print("Example: python Ta.py CIT.out")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = os.path.basename(input_file) + ".Ta"
    
    analyze_chunk_file(input_file, output_file)