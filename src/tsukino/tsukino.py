import sys
import os
import subprocess
from pathlib import Path
import rad_tui_basic  # Pulling in your dependency

def main():
    my_dir = Path.cwd()

    # 1. Check for filename argument or default to 'untitled.txt'
    if len(sys.argv) >= 2 and sys.argv[1].strip():
        filename = sys.argv[1]
    else:
        filename = "untitled.txt"

    target_file_path = my_dir / filename

    # 2. Create the file if it does not exist yet
    if not target_file_path.exists():
        target_file_path.touch()
        print(f"Created new file: '{filename}'")

    absolute_target_file = target_file_path.resolve()

    # 3. Dynamically find installed rad-tui-ide package path
    rad_tui_dir = Path(rad_tui_basic.__file__).parent.resolve()
    
    # Locate the json configuration inside the installed package
    tsukino_json_path = rad_tui_dir / "projects" / "examples" / "tsukino.json"

    try:
        # Move to package directory to execute
        os.chdir(rad_tui_dir)
        
        # 4. Launch rad-tui-ide
        subprocess.run([
            "rad-tui-ide", 
            "-run", 
            str(tsukino_json_path), 
            str(absolute_target_file)
        ], check=True)
        
    except FileNotFoundError:
        print("Error: Could not find rad-tui-ide executable. Is it installed?")
    except subprocess.CalledProcessError as e:
        print(f"Error: rad-tui-ide exited with code {e.returncode}")
    finally:
        # 5. Always restore original working directory
        os.chdir(my_dir)

if __name__ == "__main__":
    main()