import os
import shutil
import subprocess
import oxipng
from pathlib import Path

PNGQUANT_EXE = "F:/TheKindlyCoder/Projects/pngquant/pngquant.exe"
JPEDOPTIM_EXE = "F:/TheKindlyCoder/Projects/jpegoptim/jpegoptim.exe"

def compress_image(input_path, quality="40-70", posterize="4"):
    input_path = Path(input_path.strip('"'))
    ext = input_path.suffix.lower()
    
    try:
        if ext == ".png":
            temp_quant = input_path.with_suffix(".quant.png")
            output_name = f"{input_path.stem}_q{quality}_p{posterize}{input_path.suffix}"
            output_path = input_path.parent / output_name
            subprocess.run(
                [PNGQUANT_EXE, "--quality", quality,"--posterize", posterize,
                "--force","--output", str(temp_quant), str(input_path)],
                check=True, capture_output=True
            )
            oxipng.optimize(temp_quant, output_path, level=6, strip= oxipng.StripChunks.all())
            if temp_quant.exists():
                os.remove(temp_quant)
        elif ext in [".jpg", ".jpeg"]:
            output_name = f"{input_path.stem}_m60{input_path.suffix}"
            output_path = input_path.parent / output_name
            shutil.copy(input_path, output_path)
            subprocess.run(
                [JPEDOPTIM_EXE, "--strip-all", "-m60", str(output_path)], check=True
            )
            
        print(f"Created: {output_path.name}")
        print(f"Optimized: {input_path.name}")
        
    except subprocess.CalledProcessError as e:
        print(f"pngquant failed for {input_path.name}: {e.stderr.decode()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    file_to_compress = input("Enter the path to Image: ")
    compress_image(file_to_compress, quality="10-30", posterize="4")