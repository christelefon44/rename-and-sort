import os

FOLDER = "."          # ← change to "path/to/your/folder" if needed
EXTENSION = ".dat"

def main():
    # Get all .dat files
    files = [f for f in os.listdir(FOLDER) if f.lower().endswith(EXTENSION.lower())]
    
    if not files:
        print("No .dat files found.")
        return
    
    files.sort()  # optional: sort alphabetically first (most people want this)
    # If you want completely random order → comment out the line above
    
    print(f"Found {len(files)} files:")
    for i, fname in enumerate(files, 1):
        print(f"  {i:3d}   {fname}")
    
    print("\nThese files will be renamed to:")
    for i, fname in enumerate(files, 1):
        new_name = f"{i}{EXTENSION}"
        print(f"  {fname:20}  →  {new_name}")
    
    answer = input("\nRename files? [y/N] ").strip().lower()
    if answer not in ('y', 'yes'):
        print("Cancelled.")
        return
    
    # Actual renaming
    for i, old_name in enumerate(files, 1):
        old_path = os.path.join(FOLDER, old_name)
        new_path = os.path.join(FOLDER, f"{i}{EXTENSION}")
        
        # Prevent overwriting if 1.dat already exists
        if os.path.exists(new_path) and old_path != new_path:
            print(f"Skipping {old_name} — target {new_path} already exists")
            continue
            
        os.rename(old_path, new_path)
        print(f"Renamed: {old_name} → {i}.dat")
    
    print("\nDone.")

if __name__ == "__main__":
    main()
