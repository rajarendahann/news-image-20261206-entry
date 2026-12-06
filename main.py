import os
import importlib.util

bot_dir = os.environ.get('MAKEFUN_BOT_DIR', '.')
gen_path = os.path.join(bot_dir, 'gen_image.py')

spec = importlib.util.spec_from_file_location('gen_image', gen_path)
gen_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen_mod)

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, 'entry.png')

gen_mod.generate_image(out_path)
os.chmod(out_path, 0o644)
print(f"Successfully generated {out_path}")
